import unittest

from planner import Planner


class PlannerTest(unittest.TestCase):
    def test_earliest_first(self):
        p = Planner()
        p.add("14:00", "Review slides")
        p.add("09:30", "Team meeting")
        self.assertEqual([t for _, t in p.day()], ["Team meeting", "Review slides"])

    def test_empty_title_is_refused(self):
        with self.assertRaises(ValueError):
            Planner().add("10:00", " ")


if __name__ == "__main__":
    unittest.main()
