from ui.menu import run_cli


def main() -> None:
    try:
        run_cli()
    except KeyboardInterrupt:
        print("\nOperación cancelada por el usuario.")
    except Exception as exc:  # pragma: no cover - safety net
        print(f"\nError inesperado: {exc}")


if __name__ == "__main__":
    main()
