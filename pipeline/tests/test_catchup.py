"""Tests for the catch-up gate (Will's rule of 2026-12-08: catch-up by one
extra at a time; coded in the family of order GZ-2026-12-08-0009).

Run: python3 -m unittest discover -s pipeline/tests

The tests of record, one per shape in the order: on schedule, one behind,
many behind, a burst attempted, and the boundary the rule carries (an extra
proposed with no backlog standing).
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import catchup  # noqa: E402


class TestCatchup(unittest.TestCase):
    def test_on_schedule_the_turn_posts_the_slots_own_post(self):
        record = catchup.check_turn(slot_posts=1, backlog=0, proposed=1)
        self.assertEqual(record["status"], "allowed")
        self.assertEqual(record["allowance"], 1)
        self.assertEqual(record["cleared"], 0)
        self.assertEqual(record["backlog_after"], 0)

    def test_one_behind_the_turn_posts_one_extra_and_clears(self):
        record = catchup.check_turn(slot_posts=1, backlog=1, proposed=2)
        self.assertEqual(record["status"], "allowed")
        self.assertEqual(record["allowance"], 2)
        self.assertEqual(record["cleared"], 1)
        self.assertEqual(record["backlog_after"], 0)

    def test_many_behind_the_backlog_steps_down_by_one(self):
        record = catchup.check_turn(slot_posts=1, backlog=5, proposed=2)
        self.assertEqual(record["status"], "allowed")
        self.assertEqual(record["allowance"], 2)
        self.assertEqual(record["cleared"], 1)
        self.assertEqual(record["backlog_after"], 4)

    def test_burst_attempted_the_turn_is_refused(self):
        with self.assertRaises(catchup.CatchupRefused) as cm:
            catchup.check_turn(slot_posts=1, backlog=5, proposed=4)
        refusal = str(cm.exception)
        self.assertIn("cannot post 4 posts", refusal)  # the proposed count
        self.assertIn("the allowance is 2", refusal)  # the allowance
        self.assertIn("backlog of 5 standing", refusal)  # the backlog

    def test_extra_with_no_backlog_the_turn_is_refused(self):
        with self.assertRaises(catchup.CatchupRefused) as cm:
            catchup.check_turn(slot_posts=1, backlog=0, proposed=2)
        refusal = str(cm.exception)
        self.assertIn("cannot post 2 posts", refusal)
        self.assertIn("the allowance is 1", refusal)
        self.assertIn("no backlog stands", refusal)


if __name__ == "__main__":
    unittest.main()
