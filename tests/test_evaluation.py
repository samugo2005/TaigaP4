"""Pruebas unitarias del módulo metrics/evaluation.py (MAE, RMSE y MAPE)."""

import math

import numpy as np
import pandas as pd
import pytest

from metrics.evaluation import calculate_mae, calculate_mape, calculate_rmse

REAL = [100.0, 200.0, 300.0]
PRED = [110.0, 190.0, 300.0]


class TestCalculateMae:
    """Suite de pruebas para el Error Absoluto Medio."""

    def test_valor_conocido(self):
        # (|100-110| + |200-190| + |300-300|) / 3 = 20 / 3
        assert calculate_mae(REAL, PRED) == pytest.approx(20 / 3)

    def test_prediccion_perfecta(self):
        assert calculate_mae(REAL, REAL) == 0.0

    def test_admite_series_de_pandas(self):
        assert calculate_mae(pd.Series(REAL), pd.Series(PRED)) == pytest.approx(20 / 3)


class TestCalculateRmse:
    """Suite de pruebas para la Raíz del Error Cuadrático Medio."""

    def test_valor_conocido(self):
        # sqrt((10² + 10² + 0²) / 3) = sqrt(200 / 3)
        assert calculate_rmse(REAL, PRED) == pytest.approx(math.sqrt(200 / 3))

    def test_prediccion_perfecta(self):
        assert calculate_rmse(REAL, REAL) == 0.0

    def test_rmse_nunca_es_menor_que_mae(self):
        real = [10.0, 50.0, 30.0, 80.0]
        pred = [12.0, 20.0, 31.0, 79.0]

        assert calculate_rmse(real, pred) >= calculate_mae(real, pred)


class TestCalculateMape:
    """Suite de pruebas para el Error Porcentual Absoluto Medio."""

    def test_valor_conocido(self):
        # (10/100 + 10/200 + 0/300) / 3 * 100 = 5 %
        assert calculate_mape(REAL, PRED) == pytest.approx(5.0)

    def test_prediccion_perfecta(self):
        assert calculate_mape(REAL, REAL) == 0.0

    def test_excluye_valores_reales_cero(self):
        # El 0 se descarta para no dividir entre cero: solo cuenta |100-110| / 100.
        assert calculate_mape([0.0, 100.0], [5.0, 110.0]) == pytest.approx(10.0)

    def test_todos_los_reales_cero_devuelve_nan(self):
        assert np.isnan(calculate_mape([0.0, 0.0], [1.0, 2.0]))
