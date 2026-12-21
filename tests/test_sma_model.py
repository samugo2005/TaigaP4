"""Pruebas unitarias del módulo models/sma_model.py (media móvil simple)."""

import numpy as np
import pandas as pd
import pytest

from models.sma_model import predict_sma


class TestPredictSma:
    """Suite de pruebas para el modelo SMA recursivo."""

    def test_serie_constante_predice_la_constante(self):
        df = pd.DataFrame({"Real": [100.0] * 30})

        predicciones = predict_sma(df, steps=5, window=24)

        assert predicciones == [100.0] * 5

    def test_valores_conocidos_recursivos(self):
        # Ventana 2 sobre [1, 2, 3, 4]:
        #   p1 = (3 + 4) / 2       = 3.5
        #   p2 = (4 + 3.5) / 2     = 3.75   <- usa la predicción anterior
        #   p3 = (3.5 + 3.75) / 2  = 3.625
        df = pd.DataFrame({"Real": [1.0, 2.0, 3.0, 4.0]})

        predicciones = predict_sma(df, steps=3, window=2)

        assert predicciones == pytest.approx([3.5, 3.75, 3.625])

    def test_genera_tantas_predicciones_como_steps(self, demanda_df):
        predicciones = predict_sma(demanda_df, steps=48, window=24)

        assert len(predicciones) == 48

    def test_ignora_valores_inexistentes(self):
        df = pd.DataFrame({"Real": [2.0, np.nan, 4.0]})

        predicciones = predict_sma(df, steps=1, window=2)

        assert predicciones == [3.0]

    def test_sin_columna_real(self):
        df = pd.DataFrame({"Demanda": [1.0, 2.0, 3.0]})

        with pytest.raises(ValueError, match="columna 'Real'"):
            predict_sma(df, steps=1, window=2)

    @pytest.mark.parametrize("steps", [0, -1])
    def test_steps_no_positivo(self, demanda_df, steps):
        with pytest.raises(ValueError, match="steps"):
            predict_sma(demanda_df, steps=steps)

    @pytest.mark.parametrize("window", [0, -3])
    def test_ventana_no_positiva(self, demanda_df, window):
        with pytest.raises(ValueError, match="window"):
            predict_sma(demanda_df, steps=1, window=window)

    def test_datos_insuficientes_para_la_ventana(self):
        df = pd.DataFrame({"Real": [1.0] * 10})

        with pytest.raises(ValueError, match="No hay suficientes datos"):
            predict_sma(df, steps=1, window=24)
