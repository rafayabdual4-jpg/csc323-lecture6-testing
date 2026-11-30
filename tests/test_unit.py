from datetime import date
import unittest
from loan_policy import due_date


class UnitTests(unittest.TestCase):
    def test_new_loan_uses_five_days(self):
        actual = due_date(date(2026, 11, 9))
        self.assertEqual(actual, date(2026, 11, 14))

    def test_existing_loan_keeps_saved_date(self):
        saved = date(2026, 11, 12)
        self.assertEqual(due_date(date(2026, 11, 9), saved), saved)
