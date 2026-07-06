from __future__ import annotations

import json
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REGLES_PATH = PROJECT_ROOT / "config" / "reglas.json"


class TransactionFileError(Exception):
    """Se usa para encapsular errores de lectura de archivos."""


def load_rules(path: str | Path | None = None) -> dict[str, Any]:
    file_path = Path(path) if path else REGLES_PATH
    try:
        with file_path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError as exc:
        raise TransactionFileError(f"No se encontró el archivo de reglas: {file_path}") from exc
    except PermissionError as exc:
        raise TransactionFileError(f"Permisos insuficientes para leer reglas: {file_path}") from exc
    except json.JSONDecodeError as exc:
        raise TransactionFileError(f"JSON corrupto en reglas: {exc}") from exc


def load_transactions(path: str | Path) -> list[dict[str, Any]]:
    file_path = Path(path)
    if not file_path.exists():
        raise TransactionFileError(f"El archivo no existe: {file_path}")
    if not file_path.is_file():
        raise TransactionFileError(f"La ruta no es un archivo válido: {file_path}")

    try:
        with file_path.open("r", encoding="utf-8") as handle:
            content = handle.read()
    except PermissionError as exc:
        raise TransactionFileError(f"Permisos insuficientes: {file_path}") from exc
    except OSError as exc:
        raise TransactionFileError(f"No se pudo leer el archivo: {exc}") from exc

    if not content.strip():
        raise TransactionFileError("El archivo está vacío.")

    try:
        raw_data = json.loads(content)
    except json.JSONDecodeError as exc:
        raise TransactionFileError(f"JSON corrupto: {exc}") from exc

    if isinstance(raw_data, list):
        payload = raw_data
    elif isinstance(raw_data, dict) and isinstance(raw_data.get("transactions"), list):
        payload = raw_data["transactions"]
    elif isinstance(raw_data, dict):
        payload = [raw_data]
    else:
        raise TransactionFileError("El contenido JSON no representa una lista de transacciones.")

    if not payload:
        raise TransactionFileError("No hay registros para procesar.")

    normalized_records: list[dict[str, Any]] = []
    for item in payload:
        if isinstance(item, dict):
            normalized_records.append(item)
        else:
            normalized_records.append({"value": item})
    return normalized_records
