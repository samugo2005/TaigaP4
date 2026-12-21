# Predicción de demanda eléctrica y generación renovable

[![CI - Tests con pytest](https://github.com/samugo2005/TaigaP4/actions/workflows/ci.yml/badge.svg)](https://github.com/samugo2005/TaigaP4/actions/workflows/ci.yml)

---

## Descripción
El objetivo del proyecto es desarrollar una aplicación para la predicción de la demanda eléctrica utilizando datos históricos proporcionados por REE. El sistema integra las distintas etapas de un proceso de análisis predictivo, incluyendo la importación y preparación de datos, la separación en conjuntos de entrenamiento y prueba, el entrenamiento de modelos de series temporales y la evaluación de su precisión mediante métricas estándar. De este modo, la aplicación permite estimar la evolución futura de la demanda eléctrica y comparar el rendimiento de distintos modelos predictivos. 

---

## Novedades del Sprint 2: pruebas automatizadas e integración continua
Tras la Sprint Retrospective del primer incremento, el equipo decidió automatizar las pruebas y la integración del código. En este Sprint se ha añadido:
- **Batería de pruebas con Pytest** (carpeta `tests/`): pruebas unitarias de todos los módulos y pruebas de integración de la aplicación completa.
- **Workflow de GitHub Actions** (`.github/workflows/ci.yml`): en cada push a `main`/`develop` y en cada pull request contra `main` que modifique `src/` o `tests/` se construye el proyecto y se ejecutan automáticamente las pruebas.
- **Plan e informe de pruebas** en [`docs/plan_de_pruebas.md`](docs/plan_de_pruebas.md) y [`docs/informe_pruebas.md`](docs/informe_pruebas.md), con los casos de prueba funcionales manuales y automatizados y sus resultados.
- **Corrección de un fallo** detectado por las pruebas en el relleno por media/mediana de ventana temporal: la ventana incluía la propia fila vacía, por lo que con una ventana de N registros solo se usaban N − 1 (y con ventana 1 el relleno fallaba siempre).
- **Corrección del mensaje de error** de `main.py`: cualquier error (por ejemplo, datos insuficientes para la separación train/test) se mostraba como "Error durante la importación"; ahora se muestra "Error durante la ejecución".
- **Datasets reales de REE** en `tests/` para las pruebas de integración. Las pruebas detectaron 100 registros con demanda inferior a 15 GW, todos el 28/04/2025 entre las 11:35 y las 19:50, coincidentes con el apagón de la península ibérica.

---

## Funcionalidades
### Importación de datos
- Carga de archivos CSV.
- Detección automática de encabezados.
- Conversión automática de tipos de datos.
- Visualización de las primeras filas del dataset.
- Manejo de errores de importación.
### Preprocesado de datos
- Detección automática de valores inexistentes.
- Eliminación de filas con valores inexistentes.
- Sustitución vía media de ventana temporal (los N registros anteriores al hueco).
- Sustitución vía mediana de ventana temporal (los N registros anteriores al hueco).
- Sustitución mediante un valor constante introducido por el usuario.
- Confirmación de operaciones realizadas.
- Validación de errores durante el tratamiento de datos.
### División Train/Test
- Ventanas configurables por el usuario.
- División temporal de los datos.
- Validación de disponibilidad suficiente de datos.
- Visualización del tamaño de los conjuntos de entrenamiento y prueba.
### Modelos Predictivos
Se han implementado los modelos SMA(Simple Moving Average) y ARIMA(AutoRegressive Integrated Moving Average), los cuales son entrenados empleando exclusivamente el conjunto generado durante la separación temporal.
### Evaluación
Se emplean las métricas MAE(Mean Absolute Error), RMSE(Root Mean Squared Error) y MAPE(Mean Absolute Percentage Error) para evaluar los modelos a partir del conjunto de prueba.
El sistema mostrará de manera automática los resultados obtenidos para cada modelo, comparándolos con el fin de seleccionar cuál ofrece un menor error de predicción.

---

## Estructura
```text
TaigaP4/
│
├── .github/
│   └── workflows/
│       └── ci.yml                  # Workflow de integración continua
│
├── docs/
│   ├── documentacion_tecnica.md
│   ├── informe_pruebas.md          # Resultados de las rondas de pruebas
│   ├── investigacion_modelos_metricas.md
│   ├── plan_de_pruebas.md          # Plan de pruebas funcionales y automatizadas
│   ├── revision_documentacion.md
│   └── validacion_final_documentacion.md
│
├── src/
│   ├── main.py
│   │
│   ├── data/
│   │   ├── __init__.py
│   │   ├── importer.py
│   │   ├── preprocessor.py
│   │   └── splitter.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── sma_model.py
│   │   └── arima_model.py
│   │
│   └── metrics/
│       ├── __init__.py
│       └── evaluation.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                 # Fixtures compartidas (datos de prueba)
│   ├── test_importer.py
│   ├── test_preprocessor.py
│   ├── test_splitter.py
│   ├── test_sma_model.py
│   ├── test_arima_model.py
│   ├── test_evaluation.py
│   ├── test_integracion.py         # Pruebas de integración (marcador integration)
│   ├── test_datos_reales.py        # Pruebas de integración con los datasets de REE
│   ├── Dataset_Prevision_Demanda.csv     # REE, ene 2025 - ene 2026, cada 5 min
│   └── Dataset_Optimizacion_Demanda.csv  # REE, ene 2025 - nov 2026, cada 5 min
│
├── .gitignore
├── pyproject.toml                  # Configuración de Pytest
├── README.md
└── requirements.txt
```

---

## Tecnologías
- Python
- Git
- Github
- GitHub Actions
- Pytest
- Pandas
- NumPy
- Statsmodels
- Scikit-learn
- Visual Studio Code

---

## Requisitos
Para poder ejecutar la aplicación será necesario disponer de:
- Python 3.10 o superior
- Pip instalado y configurado
- Archivo CSV de datos de demanda eléctrica

Dependencias del proyecto:
- Pandas
- Numpy
- Statsmodels
- Scikit-learn

Dependencias para las pruebas:
- Pytest
- pytest-cov

---

## Instalación y ejecución
En primer lugar será necesario clonar el repositorio: 
```bash
git clone https://github.com/samugo2005/TaigaP4
```
Posteriormente se accederá a dicho repositorio ejecutando:
```bash
cd TaigaP4
```
Se instalarán las dependencias citadas anteriormente mediante el archivo requirements.txt que las contiene, empleando el comando pip install:
```bash
pip install -r requirements.txt
```
A continuación, para poder acceder al directorio fuente, será necesario trasladarse a la carpeta src, dentro de la cual se podrá ejecutar el programa contenido en main.py:
```bash
cd src
python main.py
```

---

## Pruebas automatizadas
Las pruebas están escritas con **Pytest** y se encuentran en la carpeta `tests/`. Cada fichero `test_*.py` prueba un módulo de `src/` y agrupa sus pruebas en clases `Test*`.

| Fichero | Módulo probado | Qué se comprueba |
|---|---|---|
| `test_importer.py` | `data/importer.py` | Separadores `,` `;` tab y `\|`, conversión de tipos, codificación cp1252, CSV inexistente, vacío, sin columna `Real` o con encabezados vacíos. |
| `test_preprocessor.py` | `data/preprocessor.py` | Detección de huecos, eliminación de filas, relleno por media, mediana (ventana de N registros anteriores) y constante, validación de parámetros. |
| `test_splitter.py` | `data/splitter.py` | Tamaños de train/test, orden cronológico, continuidad entre conjuntos y errores por falta de datos. |
| `test_sma_model.py` | `models/sma_model.py` | Predicción recursiva con valores conocidos, número de predicciones y validación de parámetros. |
| `test_arima_model.py` | `models/arima_model.py` | Entrenamiento, número de predicciones, caso ARIMA(0,1,0) y validación de parámetros. |
| `test_evaluation.py` | `metrics/evaluation.py` | MAE, RMSE y MAPE con valores calculados a mano, predicción perfecta y reales iguales a cero. |
| `test_integracion.py` | Aplicación completa | Flujo CSV → preprocesado → train/test → SMA y ARIMA → métricas, y ejecución de `main.py` simulando la entrada por teclado. |
| `test_datos_reales.py` | Aplicación completa con datos de REE | Importación de los dos datasets reales (columnas, tipos, registros cada 5 minutos, valores anómalos), predicción de 6 horas con SMA y ARIMA con MAPE < 15 % y ejecución de `main.py` sobre el dataset de previsión. |

En total hay **94 pruebas** (75 unitarias y 19 de integración) con una cobertura del **93 %** del código de `src/`.

Las pruebas de integración están marcadas con `@pytest.mark.integration` (marcador registrado en `pyproject.toml`), lo que permite ejecutarlas por separado.

Instalar las herramientas de pruebas:
```bash
pip install pytest pytest-cov
```
Ejecutar todas las pruebas desde la raíz del repositorio:
```bash
pytest -v
```
Ejecutar solo las pruebas unitarias o solo las de integración:
```bash
pytest -m "not integration"
pytest -m integration
```
Ver la cobertura de código:
```bash
pytest --cov=src --cov-report=term-missing
```

---

## Integración continua (GitHub Actions)
El workflow `.github/workflows/ci.yml` se ejecuta automáticamente en cada push a `main` o `develop` y en cada pull request contra `main` que modifiquen el código fuente (`src/`), las pruebas (`tests/`), las dependencias o la propia configuración de CI. Un cambio solo de documentación no lo lanza. También se puede ejecutar de forma manual desde la pestaña **Actions**.

```text
push / pull request
        │
        ▼
┌────────────────┐
│  Construcción  │  instala dependencias, compila src/ y comprueba que main.py importa
└───────┬────────┘
        │ (needs: build)
   ┌────┴──────────────────────┐
   ▼                           ▼
┌──────────────────────┐  ┌────────────────────────┐
│  Tests unitarios     │  │  Tests de integración  │   (en paralelo)
│  Python 3.10 y 3.12  │  │  Python 3.12           │
│  + cobertura         │  │                        │
└──────────────────────┘  └────────────────────────┘
        │                           │
        └────────────┬──────────────┘
                     ▼
        ✔ / ✘ en el commit y en el pull request
```

- **Construcción**: si el código no compila o no se puede importar, el pipeline se detiene sin lanzar las pruebas.
- **Tests unitarios**: se ejecutan con una matriz de dos versiones de Python para garantizar el requisito "Python 3.10 o superior" y muestran la cobertura en el log.
- **Tests de integración**: ejecutan la aplicación completa en otra máquina virtual, en paralelo con los unitarios.
- Cada job guarda un informe JUnit XML como artefacto descargable desde la ejecución en GitHub Actions.

Antes de integrar un cambio en `main` se abre un pull request; solo se fusiona si todos los jobs del workflow terminan en verde.

---

## Funcionamiento de la aplicación

La aplicación sigue un flujo secuencial que permite cargar datos históricos de demanda eléctrica, prepararlos para su análisis, entrenar modelos predictivos y evaluar su rendimiento.

Tras realizar los pasos detallados anteriormente, el sistema **cargará el archivo CSV**. De no existir o presentar errores, el programa devolverá una salida que informa del problema y cancelará la aplicación. No obstante, si el CSV es adecuado, se leerán los encabezados, convertirán los datos y mostrarán previsualizaciones de las primeras filas, además de información del dataset. 

Una vez cargados los datos, se procederá al **análisis del dataset**, a fin de detectar valores inexistentes (celdas vacías o NaN) y numerarlos, mostrando esta información en la terminal y pasando a la fase de **preprocesado de datos**. 

En esta etapa, el usuario seleccionará, desde la consola, el método a emplear para tratar dichos datos. Las opciones disponibles serán las ya citadas en las funcionalidades. Tras recibir la confirmación del usuario, el sistema mostrará una nueva previsualización de los datos y verificará que han desaparecido los valores inexistentes, pasando a la siguiente fase.

Si no se detectan valores inexistentes durante el análisis inicial del dataset, el sistema continuará directamente con la separación temporal de los datos. 
 
Tras el preprocesado, se realizará la **separación temporal del dataset**. El usuario introducirá el tamaño de los conjuntos de entrenamiento y prueba, donde el primero contendrá los datos históricos empleados para construir el modelo y el segundo, los reservados para evaluar predicciones. Se comprobará la existencia suficiente de datos para realizar la operación y mostrarán el número de registros de cada conjunto.

Posteriormente, se procederá al **entrenamiento de los modelos predictivos** SMA y ARIMA. El modelo SMA genera predicciones empleando una media móvil simple, mientras que el modelo  ARIMA se entrena utilizando el conjunto de entrenamiento y considerando la evolución temporal de la serie.

Ambos **modelos** generarán una serie de **predicciones** que se mostrarán por pantalla y tendrán el mismo horizonte temporal que el conjunto de prueba. 

Dichas predicciones serán **evaluadas** empleando distintas **métricas** de precisión: MAE, RMSE, MAPE.

Finalmente, la aplicación **comparará los resultados** obtenidos para ambos modelos, tomando de referencia el valor del RMSE.

Podríamos concluir, por tanto, que el flujo de uso del programa sería el siguiente:
1. Introducir la ruta del archivo CSV.
2. Revisar la previsualización de los datos.
3. Detectar posibles valores inexistentes.
4. Aplicar el método de tratamiento deseado.
5. Definir el tamaño de los conjuntos de entrenamiento y prueba.
6. Entrenar los modelos SMA y ARIMA.
7. Generar predicciones.
8. Evaluar los modelos mediante MAE, RMSE y MAPE.
9. Comparar los resultados obtenidos.

---

## Modelos implementados
### SMA (Simple Moving Average)
Se trata de un modelo basado en la media móvil simple de una ventana temporal configurable. Se caracteriza por su sencilla implementación, bajo coste computacional y fácil interpretación; pero cuenta también con desventajas, como la falta de estacionalidad y la dificultad de modelar tendencias complejas. 
### ARIMA (AutoRegressive Integrated Moving Average)
Es un modelo estadístico ampliamente utilizado para el análisis y predicción de series temporales.  Su especificación en series temporales permite el modelado de las mismas a un alto nivel de precisión, pero conlleva a una mayor complejidad computacional, requiriendo un mayor ajuste de parámetros.

---

## Métricas
### MAE(Mean Absolute Error) 
MAE = (1/n) · Σ |yᵢ − ŷᵢ| t.q. yᵢ=valor real, ŷᵢ=valor predicho

Error absoluto medio entre los valores reales y las predicciones.
### RMSE (Root Mean Squared Error)

RMSE = √[(1/n) · Σ (yᵢ − ŷᵢ)²] t.q. yi=valor real, ŷi=valor predicho, n=número de observaciones

Se trata de la métrica principal para la comparación de modelos. Mide la desviación promedio de las predicciones respecto a los valores reales. Cuanto menor es el RMSE, mejor es la predicción.
### MAPE (Mean Absolute Percentage Error)

MAPE = (100/n) · Σ |(yi - ŷi)/yi| t.q. yi=valor real, ŷi=valor predicho, n =número de observaciones

Indica el error medio como un porcentaje respecto al valor real.

---

## Conclusión

Se ha desarrollado una aplicación para la predicción de la demanda eléctrica a partir de datos históricos. El sistema permite importar y preprocesar datos, generar predicciones mediante los modelos SMA y ARIMA y evaluar su precisión utilizando las métricas MAE, RMSE y MAPE. Además, la comparación de resultados permite identificar el modelo que ofrece un mejor rendimiento para los datos analizados. En el segundo Sprint se ha incorporado una batería de pruebas automatizadas con Pytest y un flujo de integración continua con GitHub Actions que valida cada cambio antes de integrarlo en la rama principal.
