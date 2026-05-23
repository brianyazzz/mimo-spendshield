from statistics import mean

from .models import Invoice, RiskSignal, VendorProfile


def evaluate_invoice(invoice: Invoice, vendor: VendorProfile, history: list[Invoice]) -> list[RiskSignal]:
    signals: list[RiskSignal] = []
    if invoice.bank_account not in vendor.known_bank_accounts:
        signals.append(RiskSignal("high", "new_bank_account", "Invoice uses a bank account not seen in the vendor profile.", "E_bank_account"))
    if invoice.amount > vendor.usual_max_amount:
        signals.append(RiskSignal("high", "amount_above_policy", f"Amount {invoice.amount:.2f} exceeds usual max {vendor.usual_max_amount:.2f}.", "E_amount"))
    if history:
        avg = mean(item.amount for item in history)
        if invoice.amount >= avg * 2.5:
            signals.append(RiskSignal("medium", "amount_spike", f"Amount is {invoice.amount / avg:.1f}x historical average.", "E_history"))
        if any(item.invoice_id == invoice.invoice_id for item in history):
            signals.append(RiskSignal("high", "duplicate_invoice_id", "Invoice ID already appears in payment history.", "E_invoice_id"))
    lowered = invoice.description.lower()
    if any(term in lowered for term in ["urgent", "wire today", "new account", "confidential"]):
        signals.append(RiskSignal("medium", "social_engineering_language", "Description contains urgency or account-change language.", "E_description"))
    if not invoice.approver:
        signals.append(RiskSignal("medium", "missing_approver", "No approver is attached to the invoice.", "E_approver"))
    return signals
