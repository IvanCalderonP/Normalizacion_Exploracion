from core.normalizador import NormalizationResult

for path in [
    'data/transacciones_validas.json',
    'data/transacciones_invalidas.json',
    'data/transacciones_mixtas.json',
]:
    result = NormalizationResult(path)
    result.process()
    print(f"{path} -> {len(result.valid_transactions)} válidas, {len(result.invalid_transactions)} inválidas")
