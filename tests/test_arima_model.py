"""Pruebas unitarias del módulo models/arima_model.py."""

import numpy as np
import pandas as pd
import pytest

from models.arima_model import predict_arima, train_arima


class TestTrainArima:
    """Suite de pruebas para el entrenamiento del modelo ARIMA."""

    def test_entrena_y_devuelve_un_modelo_ajustado(self, demanda_df):
        modelo = train_arima(demanda_df, column="Real", p=2, d=1, q=0)

        assert hasattr(modelo, "forecast")
        assert modelo.nobs == len(demanda_df)

    def test_ignora_valores_inexistentes(self, df_con_huecos):
        modelo = train_arima(df_con_huecos, column="Real", p=0, d=1, q=0)

        assert modelo.nobs == 4

    def test_columna_inexistente(self, demanda_df):
        with pytest.raises(ValueError, match="no existe"):
            train_arima(demanda_df, column="Demanda")

    @pytest.mark.parametrize("p, d, q", [(-1, 1, 0), (1, -1, 0), (1, 1, -1)])
    def test_orden_negativo(self, demanda_df, p, d, q):
        with pytest.raises(ValueError, match="mayores o iguales que 0"):
            train_arima(demanda_df, p=p, d=d, q=q)

    def test_sin_datos_validos(self):
        df = pd.DataFrame({"Real": [np.nan, np.nan, np.nan]})

        with pytest.raises(ValueError, match="No existen datos válidos"):
            train_arima(df)


class TestPredictArima:
    """Suite de pruebas para las predicciones del modelo ARIMA."""

    def test_genera_tantas_predicciones_como_steps(self, demanda_df):
        modelo = train_arima(demanda_df, p=2, d=1, q=0)

        predicciones = predict_arima(modelo, steps=24)

        assert len(predicciones) == 24
        assert np.all(np.isfinite(predicciones))

    def test_paseo_aleatorio_repite_el_ultimo_valor(self):
        # ARIMA(0,1,0) es un paseo aleatorio: su predicción es el último valor observado.
        df = pd.DataFrame({"Real": [10.0, 12.0, 11.0, 15.0, 14.0, 18.0]})
        modelo = train_arima(df, p=0, d=1, q=0)

        predicciones = predict_arima(modelo, steps=3)

        assert list(predicciones) == pytest.approx([18.0, 18.0, 18.0])

    @pytest.mark.parametrize("steps", [0, -5])
    def test_steps_no_positivo(self, demanda_df, steps):
        modelo = train_arima(demanda_df, p=0, d=1, q=0)

        with pytest.raises(ValueError, match="steps"):
            predict_arima(modelo, steps=steps)
