from data.importer import load_csv

def main():
    print("=== SISTEMA DE PREVISIÓN DE DEMANDA ===")

    file_path = input("\nIntroduce la ruta del archivo CSV: ")

    try:
        df = load_csv(file_path)

        print("\nArchivo importado correctamente.")
        print("\nPrimeras filas del dataset:")
        print(df.head())

        print("\nInformación del dataset:")
        print(f"Filas: {len(df)}")
        print(f"Columnas: {len(df.columns)}")
        print(f"Nombres de columnas: {list(df.columns)}")

    except (FileNotFoundError, ValueError) as error:
        print(f"\nError durante la importación: {error}")


if __name__ == "__main__":
    main()
