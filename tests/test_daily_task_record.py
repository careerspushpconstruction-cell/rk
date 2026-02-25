import datetime as dt
import unittest

from daily_task_record import build_report, parse_tasks


class DailyTaskRecordTests(unittest.TestCase):
    def test_parse_tasks_with_multiple_separators(self):
        raw = "fixed bug; code review\nmet team,updated docs"
        self.assertEqual(
            parse_tasks(raw),
            ["Fixed bug", "Code review", "Met team", "Updated docs"],
        )

    def test_build_report_with_tasks(self):
        report = build_report(["Fixed bug", "Updated docs"], date=dt.date(2026, 2, 25))
        self.assertIn("# Daily Task Record - 2026-02-25", report)
        self.assertIn("- Fixed bug", report)
        self.assertIn("- Updated docs", report)

    def test_build_report_empty(self):
        report = build_report([], date=dt.date(2026, 2, 25))
        self.assertIn("- No tasks recorded", report)


if __name__ == "__main__":
    unittest.main()
