from dataclasses import dataclass
from fractions import Fraction
from random import Random
from math import ceil

SPEEDS = (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1))
POLICIES = ("edf", "rm", "dvfs_edf", "adaptive_edf")


@dataclass(frozen=True)
class Task:
    name: str
    period: int
    work: int

    def __post_init__(self):
        if not self.name or type(self.period) is not int or type(self.work) is not int:
            raise ValueError("task requires a name and integer period/work")
        if self.period <= 0 or self.work <= 0:
            raise ValueError("period and work must be positive")


@dataclass
class Job:
    task: Task
    release: int
    remaining: Fraction

    @property
    def deadline(self):
        return self.release + self.task.period


@dataclass(frozen=True)
class Result:
    released: int
    completed: int
    missed: int
    pending: int
    energy: float
    speed: float  # mean active-slot speed
    speed_changes: int = 0
    fallback_slots: int = 0


def adaptive_speed(jobs, tasks, now):
    """Screen constant-speed EDF demand through the latest active deadline.

    Include worst-case future releases due within that window. This is a
    finite-window heuristic, not a global schedulability certificate.
    """
    last = max(j.deadline for j in jobs)
    for speed in SPEEDS:
        feasible = True
        for end in range(now + 1, last + 1):
            demand = sum(ceil(j.remaining / speed) for j in jobs if j.deadline <= end)
            for task in tasks:
                first = (now // task.period + 1) * task.period
                count = max(0, (end - first) // task.period)
                demand += count * ceil(Fraction(task.work) / speed)
            if demand > end - now:
                feasible = False
                break
        if feasible:
            return speed, False
    return SPEEDS[-1], True


def simulate(tasks, horizon, policy, *, seed=0, variable_work=False):
    tasks = tuple(tasks)
    if not tasks or len({t.name for t in tasks}) != len(tasks):
        raise ValueError("tasks must be nonempty with unique names")
    if type(horizon) is not int or horizon <= 0 or policy not in POLICIES:
        raise ValueError("invalid horizon or policy")
    utilization = sum(Fraction(t.work, t.period) for t in tasks)
    speed = next((s for s in SPEEDS if s >= utilization), SPEEDS[-1]) if policy == "dvfs_edf" else SPEEDS[-1]
    rng = Random(seed)
    active_speeds = []
    changes = fallbacks = 0
    jobs = []
    released = completed = missed = 0
    energy = Fraction(0)
    for now in range(horizon + 1):
        expired = [j for j in jobs if j.deadline <= now]
        missed += len(expired)
        jobs = [j for j in jobs if j.deadline > now]
        if now == horizon:
            break
        for task in tasks:
            if now % task.period == 0:
                work = rng.randint(1, task.work) if variable_work else task.work
                jobs.append(Job(task, now, Fraction(work)))
                released += 1
        if not jobs:
            energy += Fraction(1, 20)
            continue
        job = min(jobs, key=lambda j: (j.task.period if policy == "rm" else j.deadline, j.release, j.task.name))
        if policy == "adaptive_edf":
            speed, fallback = adaptive_speed(jobs, tasks, now)
            fallbacks += int(fallback)
        if active_speeds and active_speeds[-1] != speed:
            changes += 1
        active_speeds.append(speed)
        job.remaining -= speed
        energy += Fraction(1, 10) + speed ** 3
        if job.remaining <= 0:
            jobs.remove(job)
            completed += 1
    return Result(released, completed, missed, len(jobs), float(energy),
                  float(sum(active_speeds) / len(active_speeds)) if active_speeds else 0.0,
                  changes, fallbacks)
