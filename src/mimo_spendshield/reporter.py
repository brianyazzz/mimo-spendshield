from .models import Invoice, SpendReport, VendorProfile
from .rules import evaluate_invoice


def build_report(invoice: Invoice, vendor: VendorProfile, history: list[Invoice]) -> SpendReport:
    signals = evaluate_invoice(invoice, vendor, history)
    penalty = sum(24 if signal.severity == "high" else 12 for signal in signals)
    score = max(0, 100 - penalty)
    decision = "APPROVE" if score >= 82 else "REVIEW" if score >= 55 else "HOLD"
    recommendations = [
        "Verify bank-account changes through an out-of-band vendor contact.",
        "Require finance approver sign-off before payment release.",
        "Ask MiMo-S1 for a payment-risk memo that cites only invoice evidence IDs.",
    ]
    return SpendReport(invoice.invoice_id, invoice.vendor, decision, score, signals, recommendations)
