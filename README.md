# TP1 V2 - Conciencia en el Código - Green Software 4k4

Script para medir el consumo energético y emisiones de CO2 de código Python usando la librería CodeCarbon.

## Instalación

```bash
pip install codecarbon numpy
```

## Uso

```bash
python conciencia_codigo_tp1v2.py
```

## Funcionalidades

- **Decorador**: Para medir funciones completas automáticamente
- **Context Manager**: Para medir bloques específicos de código
- **Métricas**: Tiempo de ejecución, consumo energético y emisiones de CO2
- **Equivalencias**: Cálculo de horas de procesamiento equivalentes a la compensación de árboles

## Resultados

El script genera reportes detallados que incluyen:

- Tiempo de ejecución en segundos
- Energía estimada en kWh
- CO2 equivalente total en kg
- Tasa de emisiones por hora
- Horas equivalentes que compensaría un árbol joven (30 kg CO2/año)
- Horas equivalentes que compensaría un árbol adulto (300 kg CO2/año)

## Estructura del Código

- `EmissionsResult`: Dataclass para almacenar los resultados de medición
- `track_emissions()`: Decorador para medir funciones
- `emissions_tracker()`: Context manager para medir bloques de código
- `heavy_compute()`: Función de ejemplo con multiplicación de matrices
- `pretty_print()`: Función para mostrar resultados formateados

## Proyecto Académico

Este código forma parte del Trabajo Práctico N°1 V2 de la materia Green Software, enfocado en desarrollar conciencia sobre el impacto ambiental del desarrollo de software.
