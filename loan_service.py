"""A small service boundary: date text in, a record with date text out."""
from datetime import date
from loan_policy import due_date


def create_loan_record(start_text, saved_due_text=None):
    start = date.fromisoformat(start_text)
    saved_due = date.fromisoformat(saved_due_text) if saved_due_text else None
    due = due_date(start, saved_due)
    return {"due_date": due.isoformat()}
