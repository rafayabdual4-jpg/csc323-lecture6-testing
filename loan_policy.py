"""Fictional college loan policy, carried forward from Lecture 5."""
from datetime import timedelta

STANDARD_LOAN_DAYS = 5


def due_date(start, saved_due=None):
    if saved_due is not None:
        return saved_due
    return start + timedelta(days=STANDARD_LOAN_DAYS)
