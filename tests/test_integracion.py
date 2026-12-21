"""
Pruebas de integración: ejecutan la aplicación de principio a fin.

Están marcadas con @pytest.mark.integration para que GitHub Actions las
ejecute en un job separado de las pruebas unitarias:
    pytest -m "not integration"   -> solo unitarias
    pytest -m integration         -> solo integración
"""

import numpy as np
import pytest

import main
from data.importer import load_csv
from data.preprocessor import detect_missing_values, fill_missing_values
from data.splitter import split_temporal_data
from metrics.evaluation import calculate_mae, calculate_mape, calculate_rmse
from models.arima_model import predict_arima, train_arima
from models.sma_model import predict_sma

pytestmark = pytest.mark.integration


def _simular_teclado(monkeypatch, respuestas):
    """Sustituye input() para que devuelva las respuestas indicadas en orden."""
    respuestas = iter(respuestas)
    monkeypatch.setattr("builtins.input", lambda _mensaje="": next(respuestas))


class TestFlujoCompleto:
    """Encadena los módulos igual que main.py, sin interacción por consola."""

    def test_csv_a_metricas(self, csv_demanda):
        df = load_csv(csv_demanda)
        assert detect_missing_values(df)["Real"] == 3

        df = fill_missing_values(df, "media", window_size=3)
        assert detect_missing_values(df)["Real"] == 0

        train, test = split_temporal_data(df, train_size=216, test_size=24)
        y_test = test["Real"].reset_index(drop=True)

        pred_sma = predict_sma(train, steps=len(test), window=24)
        modelo = train_arima(train, column="Real", p=5, d=1, q=0)
        pred_arima = predict_arima(modelo, steps=len(test))

        for pred in (pred_sma, pred_arima):
            assert len(pred) == 24
            mae = calculate_mae(y_test, pred)
            rmse = calculate_rmse(y_test, pred)
            mape = calculate_mape(y_test, pred)
            assert np.isfinite([mae, rmse, mape]).all()
            assert rmse >= mae >= 0
            # Con datos de demanda realistas el error no debería disparatarse.
            assert mape < 50


class TestMain:
    """Ejecuta main.py simulando lo que el usuario escribiría por teclado."""

    def test_ejecucion_completa_rellenando_con_media(self, csv_demanda, monkeypatch, capsys):
        _simular_teclado(
            monkeypatch,
            [
                str(csv_demanda),  # ruta del CSV
                "2",               # opción: rellenar con la media
                "3",               # tamaño de la ventana
                "s",               # confirmar
                "n",               # no volver al menú
                "216",             # filas de entrenamiento
                "24",              # filas de prueba
            ],
        )

        main.main()
        salida = capsys.readouterr().out

        assert "Archivo importado correctamente." in salida
        assert "Tratamiento realizado correctamente." in salida
        assert "Valores inexistentes: 3" in salida
        assert "=== COMPARACIÓN DE MODELOS ===" in salida
        assert "mejor rendimiento" in salida or "mismo RMSE" in salida

    def test_ejecucion_eliminando_filas(self, csv_demanda, monkeypatch, capsys):
        _simular_teclado(monkeypatch, [str(csv_demanda), "1", "s", "n", "200", "24"])

        main.main()
        salida = capsys.readouterr().out

        assert "Total de registros: 237" in salida
        assert "=== RESULTADOS DE EVALUACIÓN ===" in salida

    def test_archivo_inexistente_muestra_error(self, tmp_path, monkeypatch, capsys):
        _simular_teclado(monkeypatch, [str(tmp_path / "no_existe.csv")])

        main.main()
        salida = capsys.readouterr().out

        assert "Error durante la ejecución: No se encuentra el archivo" in salida

    def test_datos_insuficientes_muestra_error(self, csv_demanda, monkeypatch, capsys):
        """
        Prueba manual CP-11: antes el mensaje decía "Error durante la importación"
        aunque el error se producía en la separación train/test.
        """
        _simular_teclado(monkeypatch, [str(csv_demanda), "4", "0", "s", "n", "500", "100"])

        main.main()
        salida = capsys.readouterr().out

        assert "Error durante la ejecución: No hay suficientes datos" in salida
        assert "Error durante la importación" not in salida

    def test_tamano_no_numerico_muestra_error(self, csv_demanda, monkeypatch, capsys):
        """Prueba manual CP-12: el usuario escribe texto en lugar de un número de filas."""
        _simular_teclado(monkeypatch, [str(csv_demanda), "4", "0", "s", "n", "abc"])

        main.main()
        salida = capsys.readouterr().out

        assert "Error durante la ejecución" in salida
        assert "Error durante la importación" not in salida
