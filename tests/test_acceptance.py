"""Executable business examples at our small service boundary, not user sign-off."""
import unittest
from loan_service import create_loan_record


class AcceptanceExamples(unittest.TestCase):
    def test_college_new_loan_crosses_into_december(self):
        # Given a new loan on 30 November, when a record is created,
        # then its due date should be 5 December.
        record = create_loan_record("2026-11-30")
        self.assertEqual(record["due_date"], "2026-12-05")

    def test_college_existing_loan_keeps_promised_date(self):
        # Given a date already promised to a borrower, keep that date.
        record = create_loan_record("2026-11-09", "2026-11-12")
        self.assertEqual(record["due_date"], "2026-11-12")
