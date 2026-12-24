from dataclasses import dataclass
from fractions import Fraction

SPEEDS = (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1))
POLICIES = ("edf", "rm", "dvfs_edf")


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
    speed: float


def simulate(tasks, horizon, policy):
    tasks = tuple(tasks)
    if not tasks or len({t.name for t in tasks}) != len(tasks):
        raise ValueError("tasks must be nonempty with unique names")
    if type(horizon) is not int or horizon <= 0 or policy not in POLICIES:
        raise ValueError("invalid horizon or policy")
    utilization = sum(Fraction(t.work, t.period) for t in tasks)
    speed = next((s for s in SPEEDS if s >= utilization), SPEEDS[-1]) if policy == "dvfs_edf" else SPEEDS[-1]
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
                jobs.append(Job(task, now, Fraction(task.work)))
                released += 1
        if not jobs:
            energy += Fraction(1, 20)
            continue
        job = min(jobs, key=lambda j: (j.task.period if policy == "rm" else j.deadline, j.release, j.task.name))
        job.remaining -= speed
        energy += Fraction(1, 10) + speed ** 3
        if job.remaining <= 0:
            jobs.remove(job)
            completed += 1
    return Result(released, completed, missed, len(jobs), float(energy), float(speed))
