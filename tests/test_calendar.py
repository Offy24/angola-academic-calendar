"""Unit tests for Angola Higher Education Academic Calendar (2026/2027)."""
from __future__ import annotations

import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from angola_calendar import (
    days_until_next_exam,
    get_active_events,
    get_next_exam_window,
    load_calendar,
)
from angola_calendar.__main__ import main as cli_main


class TestAngolaAcademicCalendar(unittest.TestCase):
    def test_dataset_schema_and_legal_basis(self) -> None:
        cal = load_calendar()
        self.assertEqual(cal.country, "AO")
        self.assertEqual(cal.academic_year, "2026/2027")
        self.assertIn("135/26", cal.legal_basis)
        self.assertGreaterEqual(len(cal.events), 6)
        for ev in cal.events:
            self.assertLessEqual(ev.start_date, ev.end_date)

    def test_public_vs_private_access_exams(self) -> None:
        pub_events = get_active_events(date(2026, 8, 25), institution_type="public")
        self.assertEqual([e.id for e in pub_events], ["access_exams_public_2026"])

        priv_on_pub_date = get_active_events(date(2026, 8, 25), institution_type="private")
        self.assertEqual(priv_on_pub_date, [])

        priv_events = get_active_events(date(2026, 9, 16), institution_type="private")
        self.assertEqual([e.id for e in priv_events], ["access_exams_private_2026"])

    def test_semester_1_classes_and_exam_countdown(self) -> None:
        active = get_active_events(date(2027, 1, 15))
        self.assertEqual([e.id for e in active], ["semester_1_classes_jan_2027"])

        nxt = get_next_exam_window(date(2027, 1, 15))
        self.assertIsNotNone(nxt)
        assert nxt is not None
        self.assertEqual(nxt.id, "semester_1_exams_2027")
        self.assertEqual(days_until_next_exam(date(2027, 1, 15)), 10)

    def test_inside_exam_window_returns_zero_days(self) -> None:
        self.assertEqual(days_until_next_exam(date(2027, 1, 25)), 0)
        self.assertEqual(days_until_next_exam(date(2027, 2, 10)), 0)
        self.assertEqual(days_until_next_exam(date(2027, 2, 26)), 0)

    def test_after_dataset_end_returns_none(self) -> None:
        self.assertIsNone(get_next_exam_window(date(2027, 3, 1)))
        self.assertIsNone(days_until_next_exam(date(2027, 3, 1)))

    def test_cli_output_includes_disclaimer(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli_main(["--date", "2027-01-15"])
        self.assertEqual(code, 0)
        out = buf.getvalue()
        self.assertIn("135/26", out)
        self.assertIn("in 10 day(s)", out)
        self.assertIn("Confirma sempre as datas exatas na tua faculdade.", out)

    def test_raw_json_parses_cleanly(self) -> None:
        raw_path = Path(__file__).resolve().parents[1] / "data" / "angola-2026-2027.json"
        data = json.loads(raw_path.read_text(encoding="utf-8"))
        self.assertIn("events", data)


if __name__ == "__main__":
    unittest.main()
