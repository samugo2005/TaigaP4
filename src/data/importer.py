import csv
import pandas as pd
from pathlib import Path


def detect_separator(file_path, encoding="utf-8-sig"):
    """
    Detecta el separador utilizado en un archivo CSV.
    Contempla coma, punto y coma, tabulador y barra vertical.
    """

    with open(file_path, "r", encoding=encoding, newline="") as file:
        sample = file.read(8192)

    try:
        dialect = csv.Sniffer().sniff(
            sample,
            delimiters=",;\t|"
        )
        return dialect.delimiter

    except csv.Error:
        raise ValueError(
            "No se ha podido identificar el separador del archivo CSV."
        )


def load_csv(file_path):
    """
    Importa un archivo CSV y devuelve sus datos en un DataFrame.
    """

    path = Path(file_path)

    # Comprobar que el archivo existe
    if not path.exists():
        raise FileNotFoundError(
            f"No se encuentra el archivo: {file_path}"
        )

    if not path.is_file() or path.suffix.lower() != ".csv":
        raise ValueError("El archivo seleccionado no es un CSV válido.")

    # Probar codificaciones habituales
    encodings = ["utf-8-sig", "cp1252"]
    last_error = None

    for encoding in encodings:
        try:
            # Detectar separador
            separator = detect_separator(path, encoding)

            # Importar los datos
            df = pd.read_csv(
                path,
                sep=separator,
                encoding=encoding,
                on_bad_lines="error"
            )

            break

        except UnicodeDecodeError as error:
            last_error = error

        except pd.errors.EmptyDataError:
            raise ValueError("El archivo CSV está vacío.")

        except pd.errors.ParserError:
            raise ValueError(
                "El archivo CSV está corrupto o tiene un formato inválido."
            )

    else:
        raise ValueError(
            "No se ha podido interpretar la codificación del archivo."
        ) from last_error

    # Comprobar que existen datos
    if df.empty or len(df.columns) == 0:
        raise ValueError("El archivo CSV no contiene datos.")

    # Limpiar nombres de columnas
    df.columns = df.columns.astype(str).str.strip()

    if any(not column or column.startswith("Unnamed:") for column in df.columns):
        raise ValueError(
            "El archivo contiene encabezados vacíos o inválidos."
        )

    # Comprobar que existe la columna de demanda real
    if "Real" not in df.columns:
        raise ValueError(
            "El archivo CSV debe contener una columna llamada 'Real'."
        )

    # Comprobar que los valores de demanda real son numéricos
    df["Real"] = pd.to_numeric(df["Real"], errors="coerce")

    if df["Real"].isna().any():
        raise ValueError(
            "La columna 'Real' contiene valores vacíos o no numéricos."
        )

    # Convertir la columna temporal, si existe
    if "Hora" in df.columns:
        df["Hora"] = pd.to_datetime(
            df["Hora"],
            format="mixed",
            errors="coerce"
        )

    return df
