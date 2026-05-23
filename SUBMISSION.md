# MiMo SpendShield Submission

## Project name
MiMo SpendShield

## One-liner
Evidence-bound AI invoice and vendor-payment risk analyst powered by Xiaomi MiMo.

## Short description
MiMo SpendShield helps finance teams prevent invoice fraud before payment release. It checks invoices against vendor profiles and history, detects new bank accounts, amount spikes, duplicate IDs, urgent social-engineering language, and missing approvers, then returns APPROVE, REVIEW, or HOLD.

## MiMo integration
MiMo-7B can compress invoice PDFs, vendor master data, email threads, and payment history into evidence cards. MiMo-S1 can reason across vendor-account takeover, duplicate-payment risk, approval gaps, and payment readiness. Every payment-risk claim must cite invoice evidence IDs such as `E_bank_account`, `E_amount`, and `E_approver`.

## Verification
- `mimo-spendshield examples/risky_invoice.json`
- `mimo-spendshield examples/risky_invoice.json --prompt`
- `pytest -q`

## Proof assets
- `docs/submission-images/01-product-proof.png`
- `docs/submission-images/02-real-cli-demo.png`
- `docs/submission-images/03-architecture-mimo.png`
- `docs/submission-images/04-validation-proof.png`
- `docs/submission-images/05-github-tests-proof.png`
