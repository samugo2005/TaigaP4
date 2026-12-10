import pandas as pd


def predict_sma(
    train_df: pd.DataFrame,
    steps: int,
    window: int = 24
) -> list[float]:
    """
    Realiza una predicción multistep mediante
    Simple Moving Average (SMA) recursiva.

    Parameters
    ----------
    train_df : pd.DataFrame
        Conjunto de entrenamiento.

    steps : int
        Número de valores futuros a predecir.

    window : int
        Tamaño de la ventana de la media móvil.

    Returns
    -------
    list[float]
        Predicciones generadas.
    """

    if "Real" not in train_df.columns:
        raise ValueError(
            "El DataFrame debe contener la columna 'Real'."
        )

    if steps <= 0:
        raise ValueError(
            "steps debe ser mayor que 0."
        )

    if window <= 0:
        raise ValueError(
            "window debe ser mayor que 0."
        )

    history = (
        train_df["Real"]
        .dropna()
        .astype(float)
        .tolist()
    )

    if len(history) < window:
        raise ValueError(
            f"No hay suficientes datos para "
            f"window={window}. "
            f"Disponibles: {len(history)}"
        )

    predictions = []

    for _ in range(steps):

        prediction = (
            sum(history[-window:])
            / window
        )

        predictions.append(prediction)

        history.append(prediction)

    return predictions
