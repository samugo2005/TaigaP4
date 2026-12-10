import pandas as pd

from statsmodels.tsa.arima.model import (
    ARIMA,
    ARIMAResults
)


def train_arima(
    train_df: pd.DataFrame,
    column: str = "Real",
    p: int = 5,
    d: int = 1,
    q: int = 0
) -> ARIMAResults:
    """
    Entrena un modelo ARIMA utilizando
    la columna indicada.
    """

    if column not in train_df.columns:
        raise ValueError(
            f"La columna '{column}' no existe."
        )

    if p < 0 or d < 0 or q < 0:
        raise ValueError(
            "p, d y q deben ser mayores o iguales que 0."
        )

    serie = (
        train_df[column]
        .dropna()
        .astype(float)
        .reset_index(drop=True)
    )

    if serie.empty:
        raise ValueError(
            "No existen datos válidos para entrenar."
        )

    model = ARIMA(
        serie,
        order=(p, d, q)
    )

    return model.fit()


def predict_arima(
    fitted_model: ARIMAResults,
    steps: int
):

    if steps <= 0:
        raise ValueError(
            "steps debe ser mayor que 0."
        )

    return fitted_model.forecast(
        steps=steps
    )
