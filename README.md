# Sistema de Normalización de Transacciones

## Descripción

Este proyecto implementa un sistema modular para leer transacciones desde archivos JSON, detectar su formato, normalizarlas a un modelo único, validar los campos y permitir su exploración mediante una interfaz de línea de comandos interactiva.

## Estructura del proyecto

- main.py: punto de entrada del programa.
- config/reglas.json: reglas configurables para estados y formatos de fecha.
- core/parser.py: carga y lectura de archivos JSON.
- core/normalizador.py: orquesta el procesamiento de transacciones.
- core/validador.py: normaliza y valida cada registro.
- core/metricas.py: calcula métricas de procesamiento.
- models/transaction.py: modelo de datos normalizado.
- ui/menu.py: menú interactivo CLI.
- data/: archivos de ejemplo para pruebas.

## Requisitos

- Python 3.10 o superior.

## Instalación

1. Clone o descargue el proyecto.
2. Acceda a la carpeta del proyecto.
3. No se requieren dependencias adicionales.

## Ejecución

Ejecute:

```bash
python main.py
```

## Funcionamiento

1. El programa solicita cargar un archivo JSON.
2. Lee los registros y los clasifica en válidos e inválidos.
3. Permite filtrar por estado, moneda o fuente.
4. Muestra métricas y exporta los datos normalizados.

## Ejemplos de uso

- Cargar datos válidos: data/transacciones_validas.json
- Cargar datos con errores: data/transacciones_invalidas.json
- Cargar un conjunto mixto: data/transacciones_mixtas.json
