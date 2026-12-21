import pandas as pd


def detect_missing_values(df):
    """
    Detecta los valores inexistentes de cada columna del DataFrame.

    Args:
        df (pd.DataFrame): Datos que se quieren analizar.

    Returns:
        pd.Series: Cantidad de valores inexistentes por columna.
    """

    missing_values = df.isna().sum()

    return missing_values

def remove_missing_values(df):
    """
    Elimina las filas que contienen valores inexistentes en la columna Real.

    Args:
        df (pd.DataFrame): Datos que se quieren limpiar.

    Returns:
        pd.DataFrame: Copia del DataFrame sin filas incompletas en Real.
    """

    cleaned_df = df.dropna(subset=["Real"]).copy()

    return cleaned_df

def fill_missing_values(df, method, window_size):
    """
    Rellena los valores inexistentes de Real usando media o mediana
    de una ventana temporal hacia atrás.

    Args:
        df (pd.DataFrame): Datos que se quieren tratar.
        method (str): Método utilizado ('media' o 'mediana').
        window_size (int): Número de registros de la ventana.

    Returns:
        pd.DataFrame: Copia del DataFrame con los valores tratados.
    """

    if method not in ["media", "mediana"]:
        raise ValueError("El método debe ser 'media' o 'mediana'.")

    if window_size <= 0:
        raise ValueError("El tamaño de la ventana debe ser positivo.")

    cleaned_df = df.copy()

    # Desplazamos la serie una posición para que la ventana de cada fila
    # contenga los window_size registros ANTERIORES y no la propia fila vacía.
    previous_values = cleaned_df["Real"].shift(1)

    if method == "media":
        rolling_values = previous_values.rolling(
            window=window_size,
            min_periods=1
        ).mean()

    else:
        rolling_values = previous_values.rolling(
            window=window_size,
            min_periods=1
        ).median()

    cleaned_df["Real"] = cleaned_df["Real"].fillna(rolling_values)

    # Comprobar si quedan valores inexistentes sin rellenar
    if cleaned_df["Real"].isna().any():
        raise ValueError(
            "No se han podido rellenar todos los valores inexistentes. "
            "Puede que falten datos anteriores para calcular la ventana."
        )

    return cleaned_df

def fill_missing_with_constant(df, constant):
    """
    Sustituye los valores inexistentes de Real por una constante.

    Args:
        df (pd.DataFrame): Datos que se quieren tratar.
        constant (float): Valor utilizado para rellenar los datos.

    Returns:
        pd.DataFrame: Copia del DataFrame con los valores tratados.
    """

    cleaned_df = df.copy()

    cleaned_df["Real"] = cleaned_df["Real"].fillna(constant)

    return cleaned_df