"""Pruebas unitarias del módulo data/splitter.py (separación train/test)."""

import pandas as pd
import pytest

from data.splitter import split_temporal_data


class TestSplitTemporalData:
    """Suite de pruebas para la separación temporal de los datos."""

    @pytest.mark.parametrize("train_size, test_size", [(200, 40), (24, 24), (1, 1)])
    def test_tamanos_correctos(self, demanda_df, train_size, test_size):
        train, test = split_temporal_data(demanda_df, train_size, test_size)

        assert len(train) == train_size
        assert len(test) == test_size

    def test_test_empieza_justo_despues_de_train(self, demanda_df):
        train, test = split_temporal_data(demanda_df, 200, 40)

        assert train["Hora"].max() < test["Hora"].min()
        assert test["Hora"].min() - train["Hora"].max() == pd.Timedelta(hours=1)

    def test_ordena_por_hora_aunque_los_datos_esten_desordenados(self, demanda_df):
        desordenado = demanda_df.sample(frac=1, random_state=0)

        train, test = split_temporal_data(desordenado, 200, 40)

        assert train["Hora"].is_monotonic_increasing
        assert train["Hora"].iloc[0] == demanda_df["Hora"].min()

    def test_sin_columna_hora_respeta_el_orden_original(self):
        df = pd.DataFrame({"Real": [5.0, 4.0, 3.0, 2.0, 1.0]})

        train, test = split_temporal_data(df, 3, 2)

        assert train["Real"].tolist() == [5.0, 4.0, 3.0]
        assert test["Real"].tolist() == [2.0, 1.0]

    def test_no_modifica_el_original(self, demanda_df):
        desordenado = demanda_df.sample(frac=1, random_state=0)
        primera_hora = desordenado["Hora"].iloc[0]

        split_temporal_data(desordenado, 200, 40)

        assert desordenado["Hora"].iloc[0] == primera_hora

    @pytest.mark.parametrize("train_size, test_size", [(0, 10), (10, 0), (-5, 10), (10, -5)])
    def test_tamanos_no_positivos(self, demanda_df, train_size, test_size):
        with pytest.raises(ValueError, match="mayores que 0"):
            split_temporal_data(demanda_df, train_size, test_size)

    def test_datos_insuficientes(self, demanda_df):
        with pytest.raises(ValueError, match="No hay suficientes datos"):
            split_temporal_data(demanda_df, 230, 20)
