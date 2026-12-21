# Plan de pruebas funcionales y pruebas automatizadas

---

## Objetivo
Este documento recoge el plan de pruebas de la historia de usuario **#11 "Plan de Pruebas Funcionales y Pruebas Automatizadas"** del Sprint *Práctica 5*. Su objetivo es comprobar, antes de la release, que todas las funcionalidades implementadas en el primer incremento funcionan correctamente, tanto en escenarios positivos como negativos, y que cualquier cambio futuro en el código se valida automáticamente mediante integración continua.

Los resultados de la ejecución de este plan se encuentran en [informe_pruebas.md](informe_pruebas.md).

---

## Funcionalidades clave identificadas
Tras revisar las historias de usuario implementadas (#2 *Subsistema de previsión de demanda* y su documentación técnica), se han identificado las siguientes funcionalidades a probar:

| ID | Funcionalidad | Módulo |
|---|---|---|
| F1 | Carga de datos CSV (separador, codificación, tipos, validaciones) | `src/data/importer.py` |
| F2 | Preprocesado de datos: detección de valores inexistentes, eliminación de filas y relleno por media, mediana o constante | `src/data/preprocessor.py` |
| F3 | Separación temporal en conjuntos de entrenamiento y prueba | `src/data/splitter.py` |
| F4 | Creación de los modelos de predicción SMA y ARIMA y realización de predicciones | `src/models/` |
| F5 | Métricas del modelo (MAE, RMSE, MAPE) y comparación de modelos | `src/metrics/evaluation.py` |
| F6 | Flujo completo de la aplicación por consola | `src/main.py` |

**Funcionalidades no aplicables en este incremento.** La visualización gráfica de las predicciones y el guardado/recuperación del modelo desde disco pertenecen a las historias #3 *Cargador de modelos predictivos*, #4 *Visualizador de modelos predictivos* y #6 *Visualizador de demanda*, que siguen en el Product Backlog. Se añadirán a este plan cuando se implementen.

---

## Tipos de prueba

| Tipo | Herramienta | Qué valida | Dónde se ejecuta |
|---|---|---|---|
| **Unitarias** | Pytest | Cada función de `src/` de forma aislada, con datos pequeños y resultados calculados a mano | Local y GitHub Actions (job *Tests unitarios*, Python 3.10 y 3.12) |
| **Integración** | Pytest (`@pytest.mark.integration`) | Encadenamiento de todos los módulos y ejecución de `main.py` simulando la entrada por teclado | Local y GitHub Actions (job *Tests de integración*) |
| **Con datos reales** | Pytest (`@pytest.mark.integration`) | Importación y modelado con los datasets de REE de `tests/` | Local y GitHub Actions (job *Tests de integración*) |
| **Funcionales manuales** | Consola (`python main.py`) | Casos de uso completos realizados por un usuario | Local, por los desarrolladores |
| **Construcción** | `compileall` + importación | Que el código compila y la aplicación arranca | GitHub Actions (job *Construcción*) |

Entorno: Python 3.10 y 3.12 (GitHub Actions, `ubuntu-latest`) y Python 3.13 (local), Pytest 9, pytest-cov, pandas, NumPy, statsmodels y scikit-learn.

---

## Casos de prueba automatizados
Cada fichero de `tests/` agrupa sus casos en clases `Test*`. Las *fixtures* compartidas (datos sintéticos reproducibles y CSV temporales) están en `tests/conftest.py`.

| Funcionalidad | Fichero | Casos positivos | Casos negativos (manejo de errores) |
|---|---|---|---|
| F1 | `test_importer.py` | Separadores `,` `;` tab y `\|`; conversión de `Real` a numérico y de `Hora` a fecha; limpieza de encabezados; codificación cp1252 | Fichero inexistente; extensión distinta de `.csv`; CSV vacío; sin columna `Real`; encabezados vacíos |
| F2 | `test_preprocessor.py` | Recuento por columna; eliminación solo de filas sin `Real`; media y mediana de los N registros anteriores; ventana de 1 registro; relleno con constante; el DataFrame original no se modifica | Método distinto de media/mediana; ventana ≤ 0; hueco en la primera fila |
| F3 | `test_splitter.py` | Tamaños exactos; test empieza justo después de train; ordenación por `Hora`; orden original sin `Hora` | Tamaños ≤ 0; datos insuficientes |
| F4 | `test_sma_model.py`, `test_arima_model.py` | SMA recursiva con valores conocidos; serie constante; nº de predicciones; ARIMA entrenado; ARIMA(0,1,0) repite el último valor | Sin columna `Real`; `steps` ≤ 0; ventana ≤ 0 o mayor que los datos; orden ARIMA negativo; serie sin datos válidos |
| F5 | `test_evaluation.py` | MAE, RMSE y MAPE con valores calculados a mano; predicción perfecta = 0; RMSE ≥ MAE | Valores reales iguales a 0 en MAPE (se excluyen o devuelve NaN) |
| F6 | `test_integracion.py` | Flujo CSV → métricas; `main.py` completo rellenando con media y eliminando filas | Fichero inexistente; datos insuficientes; tamaño de train no numérico |
| F1–F6 | `test_datos_reales.py` | Columnas, tipos y registros cada 5 minutos de los dos datasets de REE; predicción de 6 h con MAPE < 15 %; `main.py` con el dataset real | Detección de valores fuera de rango (solo admitidos el día del apagón del 28/04/2025) |

En total: **94 pruebas automatizadas** (75 unitarias y 19 de integración).

---

## Casos de prueba funcionales manuales
Se ejecutan desde la carpeta `src/` con `python main.py`, introduciendo por teclado las entradas indicadas. `demanda_con_huecos.csv` es un CSV de 96 registros horarios con 3 valores inexistentes en `Real`, dos de ellos consecutivos.

| ID | Func. | Acción del usuario (entradas) | Resultado esperado | Escenario |
|---|---|---|---|---|
| CP-01 | F1–F6 | `tests/Dataset_Prevision_Demanda.csv` → train `2016` → test `288` | Importa 114 048 registros sin huecos, entrena SMA y ARIMA, muestra MAE/RMSE/MAPE y el modelo con menor RMSE | Positivo |
| CP-02 | F1 | Ruta de un fichero que no existe | Mensaje "No se encuentra el archivo" y fin controlado | Negativo |
| CP-03 | F1 | Ruta de un fichero `.txt` | Mensaje "El archivo seleccionado no es un CSV válido" | Negativo |
| CP-04 | F1 | CSV sin columna `Real` | Mensaje "El archivo CSV debe contener una columna llamada 'Real'" | Negativo |
| CP-05 | F2 | CSV con huecos → opción `1` → `s` → `n` → `60` → `24` | Se eliminan 3 filas (quedan 93) y continúa hasta la comparación | Positivo |
| CP-06 | F2 | CSV con huecos → opción `2` → ventana `3` → `s` → `n` → `60` → `24` | 0 valores inexistentes, 96 registros, comparación de modelos | Positivo |
| CP-07 | F2 | CSV con huecos → opción `3` → ventana `1` → `s` → volver `s` → opción `3` → ventana `3` → `s` → `n` → `60` → `24` | Con ventana 1 el segundo hueco consecutivo no tiene registro anterior: mensaje de error controlado y vuelta al menú; con ventana 3 se completa | Negativo + positivo |
| CP-08 | F2 | CSV con huecos → opción `4` → constante `27000` → `s` → `n` → `60` → `24` | 0 valores inexistentes y comparación de modelos | Positivo |
| CP-09 | F2 | CSV con huecos → opción `2` → ventana `0` → `s` → opción `2` → ventana `3` → `s` → `n` → `60` → `24` | Mensaje "El tamaño de la ventana debe ser positivo", vuelta al menú y finalización correcta | Negativo |
| CP-10 | F2 | CSV con huecos → opción `7` → opción `2` → ventana `3` → `s` → `n` → `60` → `24` | Mensaje "Opción no válida" y vuelta al menú | Negativo |
| CP-11 | F3 | CSV con huecos → relleno por media → train `90` → test `24` | Mensaje "No hay suficientes datos. Disponibles: 96, necesarios: 114" | Negativo |
| CP-12 | F3 | CSV con huecos → relleno por media → train `abc` | Mensaje de error controlado, sin que el programa se cierre con una excepción | Negativo |

---

## Integración continua
El workflow `.github/workflows/ci.yml` ejecuta automáticamente todas las pruebas automatizadas en cada push a `main`/`develop` y en cada pull request contra `main` que modifique `src/`, `tests/`, las dependencias o la configuración de CI. Consta de tres jobs: **Construcción** → (**Tests unitarios** ‖ **Tests de integración**). Cada job guarda un informe JUnit XML como artefacto de la ejecución.

---

## Criterios de aceptación del plan
- El 100 % de las pruebas automatizadas pasan en local y en GitHub Actions.
- Cobertura de código de `src/` igual o superior al 90 %.
- Todos los casos manuales obtienen el resultado esperado.
- Todo fallo detectado se documenta en el informe, se corrige y se repite la ronda completa de pruebas.
- Un pull request solo se integra en `main` con todos los jobs de la CI en verde y tras la revisión de otro miembro del equipo.

---

## Cómo ejecutar las pruebas
```bash
pip install -r requirements.txt
pip install pytest pytest-cov
pytest -v                                   # todas las pruebas
pytest -m "not integration"                 # solo unitarias
pytest -m integration                       # solo integración
pytest --cov=src --cov-report=term-missing  # con cobertura
```
