from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Invoice:
    invoice_id: str
    vendor: str
    amount: float
    currency: str
    bank_account: str
    due_date: str
    description: str
    approver: str | None = None


@dataclass(frozen=True)
class VendorProfile:
    vendor: str
    known_bank_accounts: list[str]
    usual_max_amount: float
    approved_domains: list[str]


@dataclass(frozen=True)
class RiskSignal:
    severity: str
    label: str
    message: str
    evidence_id: str


@dataclass(frozen=True)
class SpendReport:
    invoice_id: str
    vendor: str
    decision: str
    score: int
    signals: list[RiskSignal]
    recommendations: list[str]

    def as_dict(self) -> dict[str, Any]:
        return {
            "invoice_id": self.invoice_id,
            "vendor": self.vendor,
            "decision": self.decision,
            "score": self.score,
            "signals": [s.__dict__ for s in self.signals],
            "recommendations": self.recommendations,
        }
