"""Pruebas unitarias del módulo data/importer.py (importación de CSV)."""

import pandas as pd
import pytest

from data.importer import detect_separator, load_csv


class TestDetectSeparator:
    """Suite de pruebas para la detección automática del separador."""

    @pytest.mark.parametrize("separador", [",", ";", "\t", "|"])
    def test_detecta_separadores_soportados(self, escribir_csv, separador):
        contenido = separador.join(["Hora", "Real", "Prevista"]) + "\n"
        contenido += separador.join(["2024-01-01 00:00", "25000", "24900"]) + "\n"
        contenido += separador.join(["2024-01-01 01:00", "24500", "24600"]) + "\n"
        ruta = escribir_csv(contenido)

        assert detect_separator(ruta) == separador


class TestLoadCsv:
    """Suite de pruebas para la carga y validación de archivos CSV."""

    CSV_VALIDO = (
        "Hora;Real;Prevista\n"
        "2024-01-01 00:00;25000;24900\n"
        "2024-01-01 01:00;24500;24600\n"
        "2024-01-01 02:00;24000;24100\n"
    )

    def test_carga_csv_valido(self, escribir_csv):
        df = load_csv(escribir_csv(self.CSV_VALIDO))

        assert list(df.columns) == ["Hora", "Real", "Prevista"]
        assert len(df) == 3

    def test_convierte_real_a_numerico(self, escribir_csv):
        contenido = "Hora;Real\n2024-01-01 00:00;25000\n2024-01-01 01:00;abc\n"
        df = load_csv(escribir_csv(contenido))

        assert pd.api.types.is_numeric_dtype(df["Real"])
        assert df["Real"].isna().sum() == 1

    def test_convierte_hora_a_fecha(self, escribir_csv):
        df = load_csv(escribir_csv(self.CSV_VALIDO))

        assert pd.api.types.is_datetime64_any_dtype(df["Hora"])

    def test_limpia_espacios_en_encabezados(self, escribir_csv):
        contenido = "Hora ; Real ;Prevista\n2024-01-01 00:00;1;2\n2024-01-01 01:00;3;4\n"
        df = load_csv(escribir_csv(contenido))

        assert "Real" in df.columns

    def test_admite_codificacion_windows(self, escribir_csv):
        # Un CSV guardado con Excel en Windows suele venir en cp1252.
        contenido = "Hora;Real;Descripción\n2024-01-01 00:00;25000;demanda\n2024-01-01 01:00;24000;demanda\n"
        df = load_csv(escribir_csv(contenido, encoding="cp1252"))

        assert "Descripción" in df.columns

    def test_archivo_inexistente(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            load_csv(tmp_path / "no_existe.csv")

    def test_extension_no_csv(self, escribir_csv):
        ruta = escribir_csv(self.CSV_VALIDO, nombre="datos.txt")

        with pytest.raises(ValueError, match="no es un CSV válido"):
            load_csv(ruta)

    def test_csv_vacio(self, escribir_csv):
        with pytest.raises(ValueError):
            load_csv(escribir_csv(""))

    def test_sin_columna_real(self, escribir_csv):
        contenido = "Hora;Prevista\n2024-01-01 00:00;24900\n2024-01-01 01:00;24600\n"

        with pytest.raises(ValueError, match="columna llamada 'Real'"):
            load_csv(escribir_csv(contenido))

    def test_encabezado_vacio(self, escribir_csv):
        contenido = "Hora;;Real\n2024-01-01 00:00;x;25000\n2024-01-01 01:00;y;24000\n"

        with pytest.raises(ValueError, match="encabezados vacíos"):
            load_csv(escribir_csv(contenido))
