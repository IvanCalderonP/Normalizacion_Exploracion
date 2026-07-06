from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Transaction:
    id: str
    amount: float
    currency: str
    timestamp: str
    status: str
    source: str

    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "amount": self.amount,
            "currency": self.currency,
            "timestamp": self.timestamp,
            "status": self.status,
            "source": self.source,
        }
