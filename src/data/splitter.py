import pandas as pd


def split_temporal_data(df: pd.DataFrame, train_size: int, test_size: int):
    """
    Separa un DataFrame en train y test respetando el orden temporal,
    usando cantidades exactas de registros.
    """
    if train_size <= 0 or test_size <= 0:
        raise ValueError("train_size y test_size deben ser mayores que 0.")

    total_needed = train_size + test_size
    if total_needed > len(df):
        raise ValueError(
            f"No hay suficientes datos. Disponibles: {len(df)}, necesarios: {total_needed}"
        )

    data = df.copy()
    if "Hora" in data.columns:
        data = data.sort_values("Hora").reset_index(drop=True)

    train = data.iloc[:train_size].copy()
    test = data.iloc[train_size : train_size + test_size].copy()

    return train, test
