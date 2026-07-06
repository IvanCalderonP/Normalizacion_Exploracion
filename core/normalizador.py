from __future__ import annotations

from pathlib import Path
from typing import Any

from core.parser import TransactionFileError, load_rules, load_transactions
from core.validador import normalize_transaction
from models.transaction import Transaction


class NormalizationResult:
    def __init__(self, path: str | Path) -> None:
        self.path = str(path)
        self.rules = load_rules()
        self.raw_records = load_transactions(path)
        self.valid_transactions: list[Transaction] = []
        self.invalid_transactions: list[dict[str, Any]] = []
        self.processed_count = 0

    def process(self) -> None:
        self.valid_transactions = []
        self.invalid_transactions = []
        self.processed_count = len(self.raw_records)

        for raw_record in self.raw_records:
            transaction, errors = normalize_transaction(raw_record, self.rules)
            if transaction is not None:
                self.valid_transactions.append(transaction)
            else:
                self.invalid_transactions.append(
                    {
                        "record": raw_record,
                        "errors": errors,
                    }
                )

    def export_normalized(self, output_path: str | Path) -> None:
        output = [transaction.to_dict() for transaction in self.valid_transactions]
        Path(output_path).write_text(__import__("json").dumps(output, indent=2, ensure_ascii=False), encoding="utf-8")
