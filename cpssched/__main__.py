import argparse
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
    parser = argparse.ArgumentParser()
    parser.add_argument("--variable-work", action="store_true")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout)
    writer.writerow(["workload", "policy", "released", "completed", "missed", "pending", "energy", "speed", "speed_changes", "fallback_slots", "seed", "variable_work"])
    for name, tasks in WORKLOADS.items():
        horizon = lcm(*(t.period for t in tasks))
        for policy in POLICIES:
            writer.writerow([name, policy, *asdict(simulate(tasks, horizon, policy, seed=args.seed, variable_work=args.variable_work)).values(), args.seed, args.variable_work])


if __name__ == "__main__":
    main()
