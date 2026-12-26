import unittest
from fractions import Fraction
from cpssched.simulator import Task, Job, adaptive_speed, simulate, POLICIES


class AdaptiveTests(unittest.TestCase):
    def test_slack_and_urgent_work(self):
        t = Task("a", 4, 1)
        j = Job(t, 0, Fraction(1))
        self.assertEqual(adaptive_speed([j], [t], 0), (Fraction(1, 4), False))
        self.assertEqual(adaptive_speed([j], [t], 3), (Fraction(1), False))

    def test_future_release_demand(self):
        a, b = Task("a", 2, 1), Task("b", 4, 1)
        jobs = [Job(a, 0, Fraction(1)), Job(b, 0, Fraction(1))]
        self.assertEqual(adaptive_speed(jobs, [a, b], 0), (Fraction(1), False))

    def test_overload_fallback(self):
        t = Task("a", 2, 3)
        r = simulate([t], 4, "adaptive_edf")
        self.assertGreater(r.fallback_slots, 0)
        self.assertEqual(r.missed, 2)

    def test_energy_and_completion(self):
        tasks = [Task("a", 4, 1)]
        a = simulate(tasks, 8, "adaptive_edf")
        b = simulate(tasks, 8, "edf")
        self.assertEqual(a.completed, b.completed)
        self.assertEqual(a.missed, 0)
        self.assertLess(a.energy, b.energy)

    def test_variable_work_matched_and_repeatable(self):
        tasks = [Task("a", 8, 4)]
        for policy in POLICIES:
            a = simulate(tasks, 80, policy, seed=7, variable_work=True)
            self.assertEqual(a, simulate(tasks, 80, policy, seed=7, variable_work=True))
            self.assertEqual(a.released, a.completed + a.missed + a.pending)
        self.assertEqual(simulate(tasks, 80, "edf", seed=7, variable_work=True),
                         simulate(tasks, 80, "rm", seed=7, variable_work=True))

    def test_runtime_speed_changes(self):
        tasks = [Task("a", 4, 1), Task("b", 8, 1)]
        r = simulate(tasks, 8, "adaptive_edf")
        self.assertGreater(r.speed_changes, 0)
        self.assertEqual(r.missed, 0)
