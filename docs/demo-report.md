# Demo Report

## Command

```bash
mimo-spendshield examples/risky_invoice.json
```

## Result

- Decision: `HOLD`
- Invoice: `INV-2026-0442`
- Vendor: `Northwind Cloud Services`
- Citation errors: `[]`

## Why it was held

The invoice uses a new bank account, exceeds the vendor's usual maximum, contains urgent wire-transfer language, and has no approver. SpendShield holds payment until finance verifies the bank-account change out of band.
