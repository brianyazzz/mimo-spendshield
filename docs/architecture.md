# Architecture

```text
Invoice JSON / PDF / email / ERP export
        |
        v
Invoice parser + vendor profile loader
        |
        +--> deterministic finance risk checks
        +--> evidence card builder
        |
        +--> MiMo-7B context compression
        |
        v
MiMo-S1 payment-risk reasoning
        |
        v
Citation validator
        |
        v
Decision: APPROVE / REVIEW / HOLD
```

SpendShield is designed for finance teams that need auditable payment review. Deterministic checks catch clear red flags, while MiMo turns the evidence into an explainable memo for human approvers.
