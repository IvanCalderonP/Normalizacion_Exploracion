# Nota técnica

## Partes apoyadas por IA

La estructura inicial del proyecto, la propuesta modular y parte de la lógica de parsing y validación se generaron con asistencia de IA. La implementación final fue revisada y ajustada para cumplir con la arquitectura y el flujo esperado.

## Decisiones del desarrollador

Se decidió mantener un diseño por capas, con módulos separados para lectura, normalización, validación y métricas. Además, se eligió un modelo de datos fijo y un archivo de reglas externo para facilitar la extensión futura.

## Ejemplo de sugerencia modificada

Una sugerencia inicial propuso usar expresiones regulares complejas para detectar fechas. Se modificó por una estrategia más robusta basada en varios formatos admitidos y validación con datetime, lo que mejora la claridad y evita falsos positivos.

## Aprendizajes obtenidos

La separación de responsabilidades permite escalar el sistema con menos riesgo. También quedó claro que la normalización debe ser conservadora: si un dato no puede validarse, conviene rechazarlo y registrar el motivo en vez de inventar valores.
