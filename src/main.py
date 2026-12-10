from data.importer import load_csv
from data.splitter import split_temporal_data
from data.preprocessor import (
    detect_missing_values,
    remove_missing_values,
    fill_missing_values,
    fill_missing_with_constant
)

from models.sma_model import predict_sma
from models.arima_model import train_arima, predict_arima
from metrics.evaluation import (
    calculate_mae,
    calculate_rmse,
    calculate_mape,
)
def main():
    print("=== SISTEMA DE PREVISIÓN DE DEMANDA ===")

    file_path = input("\nIntroduce la ruta del archivo CSV: ")

    try:
        #===================Bloque de Importacion y Previsualización de Datos===================

        df = load_csv(file_path)

        print("\nArchivo importado correctamente.")
        print("\n=== PREVISUALIZACIÓN DE LOS DATOS ===")

        print("\nPrimeras 10 filas:")
        print(df.head(10).to_string(index=False))

        print("\n=== INFORMACIÓN DEL DATASET ===")

        print(f"Total de registros: {len(df)}")
        print(f"Total de columnas: {len(df.columns)}")

        print("\nColumnas y tipos de datos:")
        print(df.dtypes)


        #======================Bloque de Deteccion de Valores Inexistentes======================

        print("\n=== DETECCIÓN DE VALORES INEXISTENTES ===")

        missing_values = detect_missing_values(df)

        print("\nValores inexistentes por columna:")
        print(missing_values)

        total_missing = missing_values.sum()

        print(f"\nTotal de valores inexistentes: {total_missing}")

        if total_missing == 0:
            print("El dataset no contiene valores inexistentes.")
        else:
            print("El dataset necesita preprocesamiento.")

        #========LLamada a la Interfaz de Preprocesado de Datos y Posterior Visualización de los Datos============

        df = manage_missing_values(df)

        print("\n=== PREVISUALIZACIÓN DESPUÉS DEL PREPROCESAMIENTO ===")

        print("\nPrimeras 10 filas:")
        print(df.head(10).to_string(index=False))

        print("\nInformación del dataset:")
        print(f"Total de registros: {len(df)}")
        print(f"Total de columnas: {len(df.columns)}")

        print("\nValores inexistentes restantes:")
        print(detect_missing_values(df))

        print(f"\nTotal de valores inexistentes: {detect_missing_values(df).sum()}")

    #======================Bloque de Separación Temporal======================

        train_size = int(input("\nIntroduce el número de filas para entrenar: "))
        test_size = int(input("Introduce el número de filas para probar: "))

        train_df, test_df = split_temporal_data(df, train_size, test_size)

        print("\nSeparación realizada correctamente.")

        print(
            f"Conjunto de entrenamiento: "
            f"{len(train_df)} registros"
        )

        print(
            f"Conjunto de prueba: "
            f"{len(test_df)} registros"
        )
 # =================== MODELO SMA ===================

        print("\n=== ENTRENANDO MODELO SMA ===")

        pred_sma = predict_sma(
            train_df=train_df,
            steps=len(test_df),
            window=24
        )

        print(
        f"Predicciones SMA generadas: "
        f"{len(pred_sma)}"
        )

        print("\nPrimeras predicciones SMA:")

        print(pred_sma[:5])


        # =================== MODELO ARIMA ===================

        print(
            "\n=== ENTRENANDO MODELO ARIMA ==="
        )

        arima_model = train_arima(
            train_df=train_df,
            column="Real",
            p=5,
            d=1,
            q=0
        )

        pred_arima = predict_arima(
            fitted_model=arima_model,
            steps=len(test_df)
        )

        print(
            f"Predicciones ARIMA generadas: "
            f"{len(pred_arima)}"
        )

        print(
            "\nPrimeras predicciones ARIMA:"
        )

        print(pred_arima[:5])

        print(
            "\nModelos entrenados correctamente."
        )

    print(
            "\nPrimeras predicciones ARIMA:"
        )

        print(pred_arima[:5])

        print(
            "\nModelos entrenados correctamente."
        )

        # =================== EVALUACIÓN SMA ===================

        y_test = test_df["Real"].reset_index(drop=True)

        print("\n=== EVALUANDO MODELO SMA ===")
        mae_sma = calculate_mae(y_test, pred_sma)
        rmse_sma = calculate_rmse(y_test, pred_sma)
        mape_sma = calculate_mape(y_test, pred_sma)

        # =================== EVALUACIÓN ARIMA ===================

        print("\n=== EVALUANDO MODELO ARIMA ===")
        mae_arima = calculate_mae(y_test, pred_arima)
        rmse_arima = calculate_rmse(y_test, pred_arima)
        mape_arima = calculate_mape(y_test, pred_arima)

        # =================== RESULTADOS ===================

        print("\n=== RESULTADOS DE EVALUACIÓN ===")

        print("\nMODELO SMA")
        print(f"MAE  : {mae_sma:.4f}")
        print(f"RMSE : {rmse_sma:.4f}")
        print(f"MAPE : {mape_sma:.2f}%")

        print("\nMODELO ARIMA")
        print(f"MAE  : {mae_arima:.4f}")
        print(f"RMSE : {rmse_arima:.4f}")
        print(f"MAPE : {mape_arima:.2f}%")

        # =================== COMPARACIÓN ===================

        print("\n=== COMPARACIÓN DE MODELOS ===")

        if rmse_arima < rmse_sma:
            print("\nARIMA presenta el menor RMSE y obtiene el mejor rendimiento.")
        elif rmse_sma < rmse_arima:
            print("\nSMA presenta el menor RMSE y obtiene el mejor rendimiento.")
        else:
            print("\nAmbos modelos presentan el mismo RMSE.")



    #=========================Manejo de Excepciones======================================

    except (FileNotFoundError, ValueError) as error:
        print(f"\nError durante la importación: {error}")





#=============Función para la Interfaz del Preprocesado de Datos=====================
def manage_missing_values(df):
    """
    Muestra un menú para elegir cómo tratar los valores inexistentes.
    """

    while True:
        missing_values = detect_missing_values(df)
        total_missing = missing_values.get("Real", 0)

        print("\n=== PREPROCESAMIENTO DE DATOS ===")
        print(f"Valores inexistentes: {total_missing}")

        if total_missing == 0:
            print("No hay valores inexistentes que tratar.")
            return df

        print("\nSelecciona un método de tratamiento:")
        print("1. Eliminar filas con valores inexistentes")
        print("2. Rellenar utilizando la media")
        print("3. Rellenar utilizando la mediana")
        print("4. Rellenar utilizando una constante")

        option = input("\nSelecciona una opción: ")

        try:
            if option == "1":
                print("\nSe eliminarán las filas sin valor en Real.")
                confirmation = input("¿Deseas continuar? (s/n): ")

                if confirmation.lower() == "s":
                    df = remove_missing_values(df)

                else:
                    print("Operación cancelada.")
                    continue

            elif option == "2" or option == "3":
                window_size = int(input("Introduce el tamaño de la ventana: "))

                if window_size <= 0:
                    raise ValueError("El tamaño de la ventana debe ser positivo.")

                method = "media" if option == "2" else "mediana"

                confirmation = input(
                    f"¿Confirmas el relleno mediante {method}? (s/n): "
                )

                if confirmation.lower() != "s":
                    print("Operación cancelada.")
                    continue

                df = fill_missing_values(df, method, window_size)

            elif option == "4":
                constant = float(input("Introduce la constante: "))

                confirmation = input(
                    f"¿Confirmas el relleno con {constant}? (s/n): "
                )

                if confirmation.lower() != "s":
                    print("Operación cancelada.")
                    continue

                df = fill_missing_with_constant(df, constant)

            else:
                print("Opción no válida. Inténtalo de nuevo.")
                continue

            print("\nTratamiento realizado correctamente.")

        except ValueError as error:
            print(f"\nNo se pudo completar el tratamiento: {error}")

        retry = input(
            "\n¿Quieres volver al menú de tratamiento? (s/n): "
        )

        if retry.lower() != "s":
            if df["Real"].isna().any():
                print("\nNo se puede continuar: todavía existen valores "
                    "inexistentes en la columna Real.")
                continue

            return df

if __name__ == "__main__":
    main()
