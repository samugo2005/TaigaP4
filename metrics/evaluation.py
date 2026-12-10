import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error


def calculate_mae(real, pred):
    """
    Calcula el Error Absoluto Medio (MAE).
    """
    return mean_absolute_error(real, pred)


def calculate_rmse(real, pred):
    """
    Calcula la Raíz del Error Cuadrático Medio (RMSE).
    """
    return np.sqrt(mean_squared_error(real, pred))


def calculate_mape(real, pred):
    """
    Calcula el Error Porcentual Absoluto Medio (MAPE) en porcentaje.
    """
    real_arr = np.asarray(real, dtype=float)
    pred_arr = np.asarray(pred, dtype=float)

    mask = real_arr != 0
    if not np.any(mask):
        return np.nan

    return np.mean(np.abs((real_arr[mask] - pred_arr[mask]) / real_arr[mask])) * 100
