import unittest
import demo


class Acceptance(unittest.TestCase):
    def test_capacity(self):
        workers = {"vm1": 150}
        name, events = demo.schedule(demo.sample(), workers)
        self.assertEqual((name, events[-1], workers["vm1"]), ("vm1", "Ready", 50))
        self.assertEqual(demo.schedule(demo.sample(), workers), (None, ["Pending", "Insufficient cpu"]))
