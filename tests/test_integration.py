import unittest
from loan_service import create_loan_record


class IntegrationTests(unittest.TestCase):
    def test_new_record_has_iso_date_text(self):
        record = create_loan_record("2026-11-09")
        self.assertEqual(record, {"due_date": "2026-11-14"})

    def test_service_passes_saved_date_to_policy(self):
        record = create_loan_record("2026-11-09", "2026-11-12")
        self.assertEqual(record["due_date"], "2026-11-12")
