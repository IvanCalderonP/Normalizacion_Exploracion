from __future__ import annotations

from collections import Counter
from typing import Any

from models.transaction import Transaction


def build_metrics(valid_transactions: list[Transaction], invalid_transactions: list[dict[str, Any]], processed_count: int) -> dict[str, Any]:
    metrics: dict[str, Any] = {}
    metrics["total_procesadas"] = processed_count
    metrics["total_validas"] = len(valid_transactions)
    metrics["total_invalidas"] = len(invalid_transactions)
    metrics["porcentaje_invalidos"] = round((len(invalid_transactions) / processed_count * 100) if processed_count else 0.0, 2)
    metrics["por_estado"] = dict(Counter(transaction.status for transaction in valid_transactions))
    metrics["por_moneda"] = dict(Counter(transaction.currency for transaction in valid_transactions))
    metrics["monto_total_por_moneda"] = {
        currency: round(sum(transaction.amount for transaction in valid_transactions if transaction.currency == currency), 2)
        for currency in sorted({transaction.currency for transaction in valid_transactions})
    }
    metrics["por_fuente"] = dict(Counter(transaction.source for transaction in valid_transactions))
    return metrics
