import unittest
from cpssched.simulator import Task, simulate, POLICIES


class SimulatorTests(unittest.TestCase):
    def test_exact_deadline(self):
        r = simulate([Task("a", 2, 2)], 2, "edf")
        self.assertEqual((r.completed, r.missed, r.pending), (1, 0, 0))
        self.assertAlmostEqual(r.energy, 2.2)

    def test_overload(self):
        r = simulate([Task("a", 2, 3)], 4, "edf")
        self.assertEqual((r.released, r.completed, r.missed), (2, 0, 2))

    def test_dvfs(self):
        tasks = [Task("a", 4, 1)]
        slow = simulate(tasks, 4, "dvfs_edf")
        fast = simulate(tasks, 4, "edf")
        self.assertEqual(slow.speed, 0.25)
        self.assertEqual(slow.completed, fast.completed)
        self.assertLess(slow.energy, fast.energy)

    def test_pending_and_conservation(self):
        for policy in POLICIES:
            r = simulate([Task("a", 5, 4)], 1, policy)
            self.assertEqual(r.pending, 1)
            self.assertEqual(r.released, r.completed + r.missed + r.pending)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            Task("a", 0, 1)
        with self.assertRaises(ValueError):
            simulate([Task("a", 2, 1)] * 2, 2, "edf")

    def test_priority_difference(self):
        tasks = [Task("a", 3, 1), Task("b", 5, 2)]
        for policy in POLICIES:
            self.assertEqual(simulate(tasks, 15, policy), simulate(tasks, 15, policy))
