from __future__ import annotations

import json

from core.metricas import build_metrics
from core.normalizador import NormalizationResult
from core.parser import TransactionFileError


class CLIState:
    def __init__(self) -> None:
        self.current_result: NormalizationResult | None = None
        self.current_path: str | None = None


def run_cli() -> None:
    state = CLIState()
    while True:
        print("\n=== Sistema de Normalización de Transacciones ===")
        print("1. Cargar archivo JSON")
        print("2. Mostrar todas las transacciones")
        print("3. Filtrar por estado")
        print("4. Filtrar por moneda")
        print("5. Filtrar por fuente")
        print("6. Mostrar solo inválidas")
        print("7. Ver métricas")
        print("8. Exportar datos normalizados")
        print("9. Salir")

        choice = input("Seleccione una opción: ").strip()

        if choice == "1":
            load_file(state)
        elif choice == "2":
            show_transactions(state)
        elif choice == "3":
            filter_by_status(state)
        elif choice == "4":
            filter_by_currency(state)
        elif choice == "5":
            filter_by_source(state)
        elif choice == "6":
            show_invalid(state)
        elif choice == "7":
            show_metrics(state)
        elif choice == "8":
            export_data(state)
        elif choice == "9":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


def load_file(state: CLIState) -> None:
    path = input("Ingrese la ruta del archivo JSON: ").strip()
    if not path:
        print("Ruta vacía.")
        return

    try:
        result = NormalizationResult(path)
        result.process()
        state.current_result = result
        state.current_path = path
        print(f"Archivo cargado correctamente desde {path}")
        print(f"Registros procesados: {result.processed_count}")
        print(f"Válidas: {len(result.valid_transactions)}")
        print(f"Inválidas: {len(result.invalid_transactions)}")
    except TransactionFileError as exc:
        print(f"Error al cargar archivo: {exc}")
    except json.JSONDecodeError as exc:
        print(f"JSON corrupto: {exc}")
    except PermissionError as exc:
        print(f"Permisos insuficientes: {exc}")
    except Exception as exc:  # pragma: no cover - safety net
        print(f"Error inesperado: {exc}")


def show_transactions(state: CLIState) -> None:
    if not state.current_result:
        print("Primero cargue un archivo.")
        return

    transactions = state.current_result.valid_transactions
    if not transactions:
        print("No hay transacciones válidas para mostrar.")
        return

    for transaction in transactions:
        print(transaction.to_dict())


def filter_by_status(state: CLIState) -> None:
    if not state.current_result:
        print("Primero cargue un archivo.")
        return

    status = input("Ingrese el estado a filtrar (SUCCESS, FAILED, PENDING): ").strip().upper()
    matches = [transaction for transaction in state.current_result.valid_transactions if transaction.status == status]
    if not matches:
        print("No hay coincidencias.")
        return
    for transaction in matches:
        print(transaction.to_dict())


def filter_by_currency(state: CLIState) -> None:
    if not state.current_result:
        print("Primero cargue un archivo.")
        return

    currency = input("Ingrese la moneda a filtrar (USD, EUR, GTQ): ").strip().upper()
    matches = [transaction for transaction in state.current_result.valid_transactions if transaction.currency == currency]
    if not matches:
        print("No hay coincidencias.")
        return
    for transaction in matches:
        print(transaction.to_dict())


def filter_by_source(state: CLIState) -> None:
    if not state.current_result:
        print("Primero cargue un archivo.")
        return

    source = input("Ingrese la fuente a filtrar: ").strip()
    matches = [transaction for transaction in state.current_result.valid_transactions if transaction.source == source]
    if not matches:
        print("No hay coincidencias.")
        return
    for transaction in matches:
        print(transaction.to_dict())


def show_invalid(state: CLIState) -> None:
    if not state.current_result:
        print("Primero cargue un archivo.")
        return

    if not state.current_result.invalid_transactions:
        print("No hay transacciones inválidas.")
        return

    for item in state.current_result.invalid_transactions:
        print({"record": item["record"], "errors": item["errors"]})


def show_metrics(state: CLIState) -> None:
    if not state.current_result:
        print("Primero cargue un archivo.")
        return

    metrics = build_metrics(state.current_result.valid_transactions, state.current_result.invalid_transactions, state.current_result.processed_count)
    print(json.dumps(metrics, indent=2, ensure_ascii=False))


def export_data(state: CLIState) -> None:
    if not state.current_result:
        print("Primero cargue un archivo.")
        return

    output = input("Ingrese la ruta de salida para el JSON normalizado: ").strip()
    if not output:
        print("Ruta vacía.")
        return

    try:
        state.current_result.export_normalized(output)
        print(f"Datos exportados a {output}")
    except Exception as exc:  # pragma: no cover - safety net
        print(f"Error al exportar: {exc}")
