from __future__ import annotations

import re
from datetime import datetime
from typing import Any

from models.transaction import Transaction


def normalize_transaction(raw_record: Any, rules: dict[str, Any]) -> tuple[Transaction | None, list[str]]:
    if not isinstance(raw_record, dict):
        return None, ["registro vacío"]

    if not raw_record or not any(str(value).strip() for value in raw_record.values()):
        return None, ["registro vacío"]

    errors: set[str] = set()
    normalized_data: dict[str, Any] = {}

    transaction_id = _extract_value(raw_record, ("id", "transaction_id", "txn_id", "reference", "reference_id"))
    if transaction_id is None or str(transaction_id).strip() == "":
        errors.add("id inexistente")
        errors.add("campos faltantes")
    else:
        normalized_data["id"] = str(transaction_id).strip()

    amount_value = _extract_value(raw_record, ("amount", "monto", "value", "total", "price"))
    amount, amount_errors = _parse_amount(amount_value)
    if amount_errors:
        errors.add(amount_errors)
    else:
        if amount < 0:
            errors.add("monto negativo")
        normalized_data["amount"] = amount

    currency_value = _extract_value(raw_record, ("currency", "moneda", "currency_code"))
    currency, currency_errors = _parse_currency(currency_value)
    if currency_errors:
        errors.add(currency_errors)
    else:
        normalized_data["currency"] = currency

    timestamp_value = _extract_value(raw_record, ("timestamp", "date", "fecha", "created_at", "datetime", "time", "transaction_date"))
    timestamp, timestamp_errors = _parse_timestamp(timestamp_value, rules)
    if timestamp_errors:
        errors.add(timestamp_errors)
    else:
        normalized_data["timestamp"] = timestamp

    status_value = _extract_value(raw_record, ("status", "estado", "state"))
    status, status_errors = _parse_status(status_value, rules)
    if status_errors:
        errors.add(status_errors)
    else:
        normalized_data["status"] = status

    source_value = _extract_value(raw_record, ("source", "fuente", "origin"))
    if source_value is None or str(source_value).strip() == "":
        errors.add("campos faltantes")
    else:
        normalized_data["source"] = str(source_value).strip()

    if not errors:
        return Transaction(**normalized_data), []

    return None, sorted(errors)


def _extract_value(raw_record: dict[str, Any], aliases: tuple[str, ...]) -> Any:
    for alias in aliases:
        if alias in raw_record:
            return raw_record[alias]
    return None


def _parse_amount(raw_amount: Any) -> tuple[float | None, str | None]:
    if raw_amount is None:
        return None, "monto inválido"

    if isinstance(raw_amount, (int, float)):
        return float(raw_amount), None

    if not isinstance(raw_amount, str):
        return None, "monto inválido"

    text = raw_amount.strip()
    if not text:
        return None, "monto inválido"

    text = text.replace("€", "").replace("$", "").replace(" ", "")

    if "," in text and "." in text:
        if text.rfind(",") > text.rfind("."):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif "," in text:
        text = text.replace(",", ".")

    if re.fullmatch(r"\d+", text):
        number = int(text)
        if number >= 100 and len(text) >= 3:
            return round(number / 100.0, 2), None
        return float(number), None

    try:
        return float(text), None
    except ValueError:
        return None, "monto inválido"


def _parse_currency(raw_currency: Any) -> tuple[str | None, str | None]:
    if raw_currency is None:
        return None, "moneda vacía"

    text = str(raw_currency).strip()
    if not text:
        return None, "moneda vacía"
    return text.upper(), None


def _parse_status(raw_status: Any, rules: dict[str, Any]) -> tuple[str | None, str | None]:
    if raw_status is None:
        return None, "estado desconocido"

    text = str(raw_status).strip().lower()
    mapping = rules.get("estados", {})
    if text in mapping:
        return mapping[text], None
    return None, "estado desconocido"


def _parse_timestamp(raw_timestamp: Any, rules: dict[str, Any]) -> tuple[str | None, str | None]:
    if raw_timestamp is None:
        return None, "fecha inválida"

    text = str(raw_timestamp).strip()
    if not text:
        return None, "fecha inválida"

    formats = rules.get("fecha_formatos", ["%Y-%m-%d %H:%M:%S", "%d/%m/%Y %H:%M", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d"])
    for fmt in formats:
        try:
            parsed = datetime.strptime(text, fmt)
            return parsed.isoformat(), None
        except ValueError:
            continue

    if text.endswith("Z"):
        normalized_text = text[:-1] + "+00:00"
        try:
            return datetime.fromisoformat(normalized_text).isoformat(), None
        except ValueError:
            pass

    if re.search(r"\d", text):
        return None, "fecha inexistente"
    return None, "fecha inválida"
