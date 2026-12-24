import csv
import sys
from dataclasses import asdict
from math import lcm
from .simulator import Task, POLICIES, simulate

WORKLOADS = {
    "light": (Task("sense", 4, 1), Task("control", 8, 1)),
    "moderate": (Task("sense", 4, 1), Task("control", 8, 3)),
    "overload": (Task("sense", 4, 3), Task("control", 8, 4)),
}


def main():
    writer = csv.writer(sys.stdout)
    writer.writerow(["workload", "policy", "released", "completed", "missed", "pending", "energy", "speed"])
    for name, tasks in WORKLOADS.items():
        horizon = lcm(*(t.period for t in tasks))
        for policy in POLICIES:
            writer.writerow([name, policy, *asdict(simulate(tasks, horizon, policy)).values()])


if __name__ == "__main__":
    main()
