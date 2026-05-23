# MiMo SpendShield

![MiMo SpendShield proof image](docs/submission-images/01-product-proof.png)

MiMo SpendShield is an evidence-bound AI invoice and vendor-payment risk analyst powered by Xiaomi MiMo. It helps finance teams detect invoice fraud, vendor-account takeover, duplicate-payment risk, and approval gaps before money leaves the company.

## Why it matters

Finance teams lose money when fake invoices, new bank accounts, urgent wire requests, and approval gaps slip through manual review. SpendShield turns invoice data and vendor history into evidence cards, runs deterministic risk checks, and prepares a MiMo payment-risk memo with citations.

## MiMo workflow

- MiMo-7B compresses invoice, vendor, email, and payment-history context into evidence cards.
- MiMo-S1 reasons across fraud patterns, payment readiness, and approval gaps.
- The local validator ensures each signal cites only real evidence IDs.
- Reviewers get APPROVE, REVIEW, or HOLD before payment release.

## Quick start

```bash
python -m pip install -e .[dev]
mimo-spendshield examples/risky_invoice.json
mimo-spendshield examples/risky_invoice.json --prompt
pytest -q
```

## Example output

```json
{
  "invoice_id": "INV-2026-0442",
  "decision": "HOLD",
  "citation_errors": []
}
```

## Roadmap with MiMo credits

1. Add email thread and PDF invoice extraction.
2. Add ERP connectors for NetSuite, QuickBooks, and SAP exports.
3. Use MiMo-S1 to generate payment-risk memos for approvers.
4. Add Telegram/Slack alerts for urgent high-risk payments.
5. Build benchmark cases for vendor-account takeover and duplicate-payment fraud.
