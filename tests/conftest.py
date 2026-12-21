"""
Fixtures compartidas por todas las pruebas.

Pytest carga automáticamente este fichero y pone sus fixtures a disposición
de cualquier test que las pida como parámetro.
"""

import numpy as np
import pandas as pd
import pytest


def _generar_demanda(n_horas: int, semilla: int = 42) -> pd.DataFrame:
    """
    Genera una serie horaria sintética parecida a la demanda de REE:
    un nivel base, un ciclo diario de 24 horas y un poco de ruido.
    Con la semilla fija los datos son siempre los mismos (tests reproducibles).
    """
    rng = np.random.default_rng(semilla)
    horas = pd.date_range("2024-01-01 00:00", periods=n_horas, freq="h")
    t = np.arange(n_horas)
    real = 25000 + 4000 * np.sin(2 * np.pi * t / 24) + rng.normal(0, 300, n_horas)
    prevista = real + rng.normal(0, 500, n_horas)

    return pd.DataFrame(
        {
            "Hora": horas,
            "Real": real.round(1),
            "Prevista": prevista.round(1),
        }
    )


@pytest.fixture
def demanda_df():
    """DataFrame limpio con 10 días de datos horarios (240 registros)."""
    return _generar_demanda(240)


@pytest.fixture
def df_con_huecos():
    """DataFrame pequeño con valores inexistentes en Real y en Prevista."""
    return pd.DataFrame(
        {
            "Hora": pd.date_range("2024-01-01", periods=6, freq="h"),
            "Real": [10.0, 20.0, np.nan, 40.0, np.nan, 60.0],
            "Prevista": [11.0, np.nan, 29.0, 41.0, 52.0, 61.0],
        }
    )


@pytest.fixture
def escribir_csv(tmp_path):
    """
    Devuelve una función que escribe un CSV en una carpeta temporal y
    devuelve su ruta. tmp_path es una fixture de Pytest que crea una carpeta
    única por test y la borra al terminar, así no se ensucia el repositorio.
    """

    def _escribir(contenido: str, nombre: str = "datos.csv", encoding: str = "utf-8"):
        ruta = tmp_path / nombre
        ruta.write_text(contenido, encoding=encoding)
        return ruta

    return _escribir


@pytest.fixture
def csv_demanda(tmp_path):
    """
    CSV con formato tipo REE (separador ';') de 10 días de demanda horaria,
    con 3 valores inexistentes en la columna Real para forzar el preprocesado.
    """
    df = _generar_demanda(240)
    df["Hora"] = df["Hora"].dt.strftime("%Y-%m-%d %H:%M")
    df.loc[[30, 75, 150], "Real"] = np.nan

    ruta = tmp_path / "demanda_ree.csv"
    df.to_csv(ruta, sep=";", index=False)
    return ruta
