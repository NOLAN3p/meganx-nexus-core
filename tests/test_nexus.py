import unittest
from nexus import run_demo, digest

class DemoTests(unittest.TestCase):
    def test_deterministic(self):
        self.assertEqual(run_demo(), run_demo())
    def test_stages(self):
        self.assertEqual([e["stage"] for e in run_demo()["events"]], ["PLAN","CRITIC","REPAIR","VALIDATE"])
    def test_repair(self):
        self.assertEqual(run_demo()["events"][1]["status"], "repair")
        self.assertTrue(run_demo()["validated"])
    def test_memory(self):
        self.assertEqual({m["tier"] for m in run_demo()["memory"]}, {"hot","warm","cold"})
    def test_no_side_effects(self):
        r = run_demo()
        self.assertEqual(r["external_actions"], 0)
        self.assertTrue(r["review_required"])
    def test_digest(self):
        r = run_demo()
        d = r.pop("digest")
        self.assertEqual(digest(r), d)

if __name__ == "__main__":
    unittest.main()
