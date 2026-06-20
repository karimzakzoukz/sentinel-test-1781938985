"""A simple payment processor with a deliberate bug."""
from typing import Optional


class PaymentProcessor:
    def __init__(self, max_amount: float = 1000.0):
        self.max_amount = max_amount
        self.processed_count = 0

    def process(self, amount: float) -> dict:
        """Process a payment. Returns {"status": "ok"|"error", "reason": str?}."""
        if amount < 0:
            return {"status": "error", "reason": "negative amount"}
        # BUG: the comparison uses > instead of >=, so payments equal to
        # max_amount fail incorrectly. This is the kind of bug Sentinel
        # would diagnose from a 5xx spike + stack trace.
        if amount > self.max_amount:
            return {"status": "error", "reason": "exceeds max"}
        self.processed_count += 1
        return {"status": "ok"}
