
"""
TP Nº1 V2 - Conciencia en el código
-----------------------------------
Script para medir el consumo energético y emisiones de CO2 de código Python
usando la librería CodeCarbon.

Instalación:
    pip install codecarbon numpy

Uso:
    python track_emissions_tp1.py

Funcionalidades:
  - Decorador para medir funciones completas
  - Context manager para medir bloques específicos
  - Cálculo de emisiones por hora y equivalencias con árboles
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Any, Optional, Dict
from contextlib import contextmanager
import time
import numpy as np
from codecarbon import EmissionsTracker

# Configuración del tracker
DEFAULT_CONFIG = dict(
    project_name="TP1V2_ConcienciaCodigo",
    output_dir=".",
    save_to_file=True,
    save_to_logger=False,
    measure_power_secs=1,   # cada cuanto mide el consumo
    log_level="error",
)

@dataclass
class EmissionsResult:
    runtime_s: float
    energy_kwh: float
    emissions_kg: float
    emissions_rate_kg_per_h: float

def _finalize(tracker: EmissionsTracker, start_ts: float) -> EmissionsResult:
    emissions_kg = tracker.stop()
    runtime_s = time.time() - start_ts
    # Intenta obtener el consumo energético si está disponible
    energy_kwh = 0.0
    try:
        energy_kwh = float(getattr(tracker, "_total_energy").kWh)
    except Exception:
        pass

    # Convierte a kg CO2 por hora
    hours = max(runtime_s / 3600.0, 1e-9)
    rate = emissions_kg / hours
    return EmissionsResult(runtime_s, energy_kwh, emissions_kg, rate)

def pretty_print(res: EmissionsResult, title: str = "Resultados de Emisiones"):
    print("\n" + "="*60)
    print(title)
    print("="*60)
    print(f"Tiempo de ejecución: {res.runtime_s:,.2f} s")
    print(f"Energía estimada:    {res.energy_kwh:,.6f} kWh (si disponible)")
    print(f"CO2e total:          {res.emissions_kg:,.6f} kg")
    print(f"CO2e por hora:       {res.emissions_rate_kg_per_h:,.6f} kg/h")

    # Cálculo de horas de compensación por árbol
    tree_young_kg_per_year = 30.0
    tree_adult_kg_per_year = 300.0

    def hours_to_offset(tree_kg_per_year: float, rate_kg_per_h: float) -> float:
        if rate_kg_per_h <= 0:
            return float("inf")
        # Calcula cuántas horas de procesamiento compensaría un árbol en un año
        return tree_kg_per_year / rate_kg_per_h

    h_young = hours_to_offset(tree_young_kg_per_year, res.emissions_rate_kg_per_h)
    h_adult = hours_to_offset(tree_adult_kg_per_year, res.emissions_rate_kg_per_h)

    print(f"Horas equivalentes (árbol joven ~30 kg/año):  {h_young:,.2f} h")
    print(f"Horas equivalentes (árbol adulto ~300 kg/año): {h_adult:,.2f} h")

@contextmanager
def emissions_tracker(config: Optional[Dict[str, Any]] = None, title: str = "Bloque medido"):
    cfg = dict(DEFAULT_CONFIG)
    if config:
        cfg.update(config)

    tracker = EmissionsTracker(**cfg)
    start = time.time()
    tracker.start()
    try:
        yield
    finally:
        res = _finalize(tracker, start)
        pretty_print(res, title)

def track_emissions(config: Optional[Dict[str, Any]] = None, title: str = "Función medida"):
    def decorator(func: Callable[..., Any]):
        def wrapper(*args, **kwargs):
            cfg = dict(DEFAULT_CONFIG)
            if config:
                cfg.update(config)
            tracker = EmissionsTracker(**cfg)
            start = time.time()
            tracker.start()
            try:
                return func(*args, **kwargs)
            finally:
                res = _finalize(tracker, start)
                pretty_print(res, title)
        return wrapper
    return decorator

# Funciones de prueba

@track_emissions(title="Multiplicación de matrices (decorador)")
def heavy_compute(n: int = 1200, reps: int = 6) -> float:
    """
    Multiplicación de matrices para generar carga computacional.
    """
    total = 0.0
    for _ in range(reps):
        A = np.random.rand(n, n).astype("float64")
        B = np.random.rand(n, n).astype("float64")
        C = A @ B
        total += float(C.sum())
    return total

def main():
    # Prueba con decorador
    _ = heavy_compute(n=600, reps=4)

    # Prueba con context manager
    with emissions_tracker(title="Bloque: potencia/CO2 de un bucle"):
        acc = 0.0
        for i in range(5_000_000):
            acc += (i % 7) * 0.13
        print("Acc:", acc)

if __name__ == "__main__":
    main()
