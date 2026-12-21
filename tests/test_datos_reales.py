"""
Pruebas de integración con los datasets reales de REE incluidos en tests/:
    - Dataset_Prevision_Demanda.csv    (enero 2025 - enero 2026)
    - Dataset_Optimizacion_Demanda.csv (enero 2025 - noviembre 2026)

Ambos tienen las columnas Hora, Real, Prevista y Programada con un registro
cada 5 minutos. Se comprueba que la aplicación los importa correctamente y
que los modelos SMA y ARIMA obtienen predicciones razonables con datos reales.
"""

from pathlib import Path

import pandas as pd
import pytest

import main
from data.importer import load_csv
from data.preprocessor import detect_missing_values
from data.splitter import split_temporal_data
from metrics.evaluation import calculate_mae, calculate_mape, calculate_rmse
from models.arima_model import predict_arima, train_arima
from models.sma_model import predict_sma

pytestmark = pytest.mark.integration

CARPETA_DATOS = Path(__file__).parent
DATASETS = ["Dataset_Prevision_Demanda.csv", "Dataset_Optimizacion_Demanda.csv"]

REGISTROS_POR_DIA = 24 * 12  # un registro cada 5 minutos


@pytest.fixture(scope="module", params=DATASETS)
def dataset_real(request):
    """
    Carga cada dataset una sola vez por módulo (scope="module") porque son
    ficheros grandes. Al estar parametrizada, cada test que la use se ejecuta
    dos veces: una por dataset.
    """
    return request.param, load_csv(CARPETA_DATOS / request.param)


class TestImportacionDatosReales:
    """Comprueba que los CSV reales se importan con el formato esperado."""

    def test_columnas_esperadas(self, dataset_real):
        _, df = dataset_real

        assert list(df.columns) == ["Hora", "Real", "Prevista", "Programada"]

    def test_tipos_convertidos(self, dataset_real):
        _, df = dataset_real

        assert pd.api.types.is_datetime64_any_dtype(df["Hora"])
        assert pd.api.types.is_numeric_dtype(df["Real"])
        assert df["Hora"].isna().sum() == 0

    def test_sin_valores_inexistentes_en_real(self, dataset_real):
        _, df = dataset_real

        assert detect_missing_values(df)["Real"] == 0

    def test_registros_cada_5_minutos_y_ordenados(self, dataset_real):
        _, df = dataset_real

        assert df["Hora"].is_monotonic_increasing
        assert (df["Hora"].diff().dropna() == pd.Timedelta(minutes=5)).all()

    def test_demanda_fuera_de_rango_solo_el_dia_del_apagon(self, dataset_real):
        """
        La demanda peninsular se mueve aproximadamente entre 15 y 50 GW.
        Al ejecutar esta prueba por primera vez falló: hay 100 registros por
        debajo de 15 GW, todos el 28/04/2025 entre las 11:35 y las 19:50, que
        coinciden con el apagón de la península ibérica. No es un error de
        importación sino un evento real, así que la prueba verifica que es la
        única anomalía del dataset.
        """
        _, df = dataset_real

        fuera_de_rango = df[~df["Real"].between(15000, 50000)]

        assert set(fuera_de_rango["Hora"].dt.strftime("%Y-%m-%d")) == {"2025-04-28"}
        assert len(fuera_de_rango) == 100


class TestModelosConDatosReales:
    """Entrena los modelos con una semana de datos y predice las 6 horas siguientes."""

    HORIZONTE = 6 * 12  # 6 horas de registros cada 5 minutos

    def test_sma_y_arima_predicen_con_error_acotado(self, dataset_real):
        # Última semana de entrenamiento + las 6 últimas horas (18:00-24:00) de prueba.
        # Nota: si la prueba cae en la madrugada el MAPE supera el 20 %, porque
        # SMA y ARIMA no modelan el ciclo diario (mejora prevista: SARIMA).
        _, df = dataset_real
        ultimos = df.tail(7 * REGISTROS_POR_DIA + self.HORIZONTE)

        train, test = split_temporal_data(
            ultimos, train_size=7 * REGISTROS_POR_DIA, test_size=self.HORIZONTE
        )
        y_test = test["Real"].reset_index(drop=True)

        pred_sma = predict_sma(train, steps=len(test), window=24)
        pred_arima = predict_arima(train_arima(train, p=5, d=1, q=0), steps=len(test))

        for pred in (pred_sma, pred_arima):
            assert len(pred) == len(test)
            assert calculate_rmse(y_test, pred) >= calculate_mae(y_test, pred)
            assert calculate_mape(y_test, pred) < 15


class TestMainConDatosReales:
    """Ejecuta la aplicación completa sobre el dataset de previsión."""

    def test_ejecucion_completa(self, monkeypatch, capsys):
        respuestas = iter(
            [
                str(CARPETA_DATOS / "Dataset_Prevision_Demanda.csv"),
                str(7 * REGISTROS_POR_DIA),  # filas de entrenamiento
                str(REGISTROS_POR_DIA),      # filas de prueba
            ]
        )
        monkeypatch.setattr("builtins.input", lambda _mensaje="": next(respuestas))

        main.main()
        salida = capsys.readouterr().out

        assert "Archivo importado correctamente." in salida
        assert "No hay valores inexistentes que tratar." in salida
        assert f"Conjunto de entrenamiento: {7 * REGISTROS_POR_DIA} registros" in salida
        assert "=== COMPARACIÓN DE MODELOS ===" in salida
