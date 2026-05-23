from mimo_spendshield.parser import load_case
from mimo_spendshield.rules import evaluate_invoice


def test_risky_invoice_flags_bank_amount_and_urgency():
    invoice, vendor, history = load_case("examples/risky_invoice.json")
    labels = {signal.label for signal in evaluate_invoice(invoice, vendor, history)}
    assert "new_bank_account" in labels
    assert "amount_above_policy" in labels
    assert "social_engineering_language" in labels


def test_missing_approver_is_flagged():
    invoice, vendor, history = load_case("examples/risky_invoice.json")
    labels = {signal.label for signal in evaluate_invoice(invoice, vendor, history)}
    assert "missing_approver" in labels
