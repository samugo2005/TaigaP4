"""Pruebas unitarias del módulo data/preprocessor.py (valores inexistentes)."""

import numpy as np
import pandas as pd
import pytest

from data.preprocessor import (
    detect_missing_values,
    fill_missing_values,
    fill_missing_with_constant,
    remove_missing_values,
)


class TestDetectMissingValues:
    """Suite de pruebas para la detección de valores inexistentes."""

    def test_cuenta_valores_por_columna(self, df_con_huecos):
        faltantes = detect_missing_values(df_con_huecos)

        assert faltantes["Real"] == 2
        assert faltantes["Prevista"] == 1
        assert faltantes["Hora"] == 0

    def test_dataset_limpio_devuelve_ceros(self, demanda_df):
        assert detect_missing_values(demanda_df).sum() == 0


class TestRemoveMissingValues:
    """Suite de pruebas para la eliminación de filas incompletas."""

    def test_elimina_solo_filas_sin_real(self, df_con_huecos):
        limpio = remove_missing_values(df_con_huecos)

        assert len(limpio) == 4
        assert limpio["Real"].isna().sum() == 0
        # Un hueco en otra columna (Prevista) no provoca la eliminación de la fila.
        assert limpio["Prevista"].isna().sum() == 1

    def test_no_modifica_el_original(self, df_con_huecos):
        remove_missing_values(df_con_huecos)

        assert df_con_huecos["Real"].isna().sum() == 2


class TestFillMissingValues:
    """Suite de pruebas para el relleno con media o mediana de una ventana."""

    def test_rellena_con_media(self):
        df = pd.DataFrame({"Real": [10.0, 20.0, np.nan, 40.0]})

        resultado = fill_missing_values(df, "media", window_size=2)

        # Media de los 2 registros anteriores al hueco: (10 + 20) / 2
        assert resultado.loc[2, "Real"] == 15.0

    def test_rellena_con_mediana(self):
        df = pd.DataFrame({"Real": [10.0, 20.0, 90.0, np.nan]})

        resultado = fill_missing_values(df, "mediana", window_size=3)

        # Mediana de los 3 registros anteriores al hueco: mediana(10, 20, 90)
        assert resultado.loc[3, "Real"] == 20.0

    def test_ventana_usa_los_n_registros_anteriores(self):
        """
        Con window_size = N el hueco debe rellenarse con los N registros
        anteriores. Este test detectó un fallo: la ventana incluía la propia
        fila vacía y solo se usaban N - 1 registros.
        """
        df = pd.DataFrame({"Real": [10.0, 20.0, 30.0, np.nan]})

        resultado = fill_missing_values(df, "media", window_size=2)

        assert resultado.loc[3, "Real"] == 25.0

    def test_ventana_de_un_registro(self):
        """Con window_size = 1 el hueco toma el valor del registro anterior."""
        df = pd.DataFrame({"Real": [10.0, np.nan, 30.0]})

        resultado = fill_missing_values(df, "media", window_size=1)

        assert resultado.loc[1, "Real"] == 10.0

    def test_no_quedan_valores_inexistentes(self, df_con_huecos):
        resultado = fill_missing_values(df_con_huecos, "media", window_size=3)

        assert resultado["Real"].isna().sum() == 0

    def test_no_modifica_el_original(self, df_con_huecos):
        fill_missing_values(df_con_huecos, "mediana", window_size=3)

        assert df_con_huecos["Real"].isna().sum() == 2

    def test_metodo_no_valido(self, df_con_huecos):
        with pytest.raises(ValueError, match="'media' o 'mediana'"):
            fill_missing_values(df_con_huecos, "moda", window_size=3)

    @pytest.mark.parametrize("ventana", [0, -1, -24])
    def test_ventana_no_positiva(self, df_con_huecos, ventana):
        with pytest.raises(ValueError, match="positivo"):
            fill_missing_values(df_con_huecos, "media", window_size=ventana)

    def test_hueco_en_primera_fila_no_se_puede_rellenar(self):
        df = pd.DataFrame({"Real": [np.nan, 20.0, 30.0]})

        with pytest.raises(ValueError, match="No se han podido rellenar"):
            fill_missing_values(df, "media", window_size=3)


class TestFillMissingWithConstant:
    """Suite de pruebas para el relleno con una constante."""

    def test_rellena_con_la_constante(self, df_con_huecos):
        resultado = fill_missing_with_constant(df_con_huecos, 0.0)

        assert resultado["Real"].isna().sum() == 0
        assert resultado.loc[2, "Real"] == 0.0
        assert resultado.loc[4, "Real"] == 0.0

    def test_no_toca_los_valores_existentes(self, df_con_huecos):
        resultado = fill_missing_with_constant(df_con_huecos, 99.0)

        assert resultado.loc[0, "Real"] == 10.0
        assert resultado.loc[5, "Real"] == 60.0

    def test_solo_afecta_a_la_columna_real(self, df_con_huecos):
        resultado = fill_missing_with_constant(df_con_huecos, 99.0)

        assert resultado["Prevista"].isna().sum() == 1
