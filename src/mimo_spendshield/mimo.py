from .models import Invoice, SpendReport, VendorProfile


def build_evidence(invoice: Invoice, vendor: VendorProfile) -> dict[str, str]:
    return {
        "E_invoice_id": invoice.invoice_id,
        "E_vendor": invoice.vendor,
        "E_amount": f"{invoice.amount:.2f} {invoice.currency}; vendor usual max {vendor.usual_max_amount:.2f}",
        "E_bank_account": f"invoice bank {invoice.bank_account}; known banks {', '.join(vendor.known_bank_accounts)}",
        "E_description": invoice.description,
        "E_approver": invoice.approver or "missing",
        "E_history": "historical invoices loaded for this vendor",
    }


def build_mimo_prompt(invoice: Invoice, vendor: VendorProfile, report: SpendReport) -> str:
    evidence = build_evidence(invoice, vendor)
    evidence_block = "\n".join(f"{key}: {value}" for key, value in evidence.items())
    signal_block = "\n".join(f"{s.label}: {s.severity} - {s.message} cites {s.evidence_id}" for s in report.signals) or "none"
    return f"""You are Xiaomi MiMo acting as an evidence-bound finance risk analyst.
Invoice: {invoice.invoice_id}
Vendor: {invoice.vendor}
Decision: {report.decision}
Score: {report.score}

Evidence cards:
{evidence_block}

Detected payment-risk signals:
{signal_block}

Write a concise payment-risk memo. Every claim must cite only the evidence IDs above.
Focus on invoice fraud, vendor-account takeover, duplicate payment, approval gaps, and payment release readiness.
"""


def validate_signal_citations(report: SpendReport, evidence_ids: set[str]) -> list[str]:
    return [f"{signal.label} cites unknown evidence id {signal.evidence_id}" for signal in report.signals if signal.evidence_id not in evidence_ids]
