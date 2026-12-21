# Informe de resultados de las pruebas

---

## Resumen
| | Primera ronda | Ronda final |
|---|---|---|
| Pruebas automatizadas | 4 fallidas / 89 superadas | **94 / 94 superadas** |
| Casos funcionales manuales | 10 correctos / 2 con incidencia | **12 / 12 correctos** |
| Cobertura de `src/` | 93 % | **93 %** |
| Fallos detectados y corregidos | — | **2** |

Este informe recoge la ejecución del [plan de pruebas](plan_de_pruebas.md) de la historia de usuario #11, Sprint *Práctica 5*, 21/12/2026.

---

## Entorno de ejecución
- **Local**: Windows 11, Python 3.13.7, pytest 9.2.0, pytest-cov 7.1.0.
- **GitHub Actions**: `ubuntu-latest`, Python 3.10 y 3.12, workflow `.github/workflows/ci.yml`.

---

## Primera ronda de pruebas

### Pruebas automatizadas
Se ejecutó `pytest -v` sobre el código original de `main`:

```text
FAILED tests/test_preprocessor.py::TestFillMissingValues::test_rellena_con_media - assert np.float64(20.0) == 15.0
FAILED tests/test_preprocessor.py::TestFillMissingValues::test_rellena_con_mediana - assert np.float64(55.0) == 20.0
FAILED tests/test_preprocessor.py::TestFillMissingValues::test_ventana_usa_los_n_registros_anteriores - assert np.float64(30.0) == 25.0
FAILED tests/test_preprocessor.py::TestFillMissingValues::test_ventana_de_un_registro - ValueError: No se han podido rellenar todos los valores inexistentes. ...
================= 4 failed, 71 passed, 18 deselected in 3.40s ==================
```

El mismo resultado se obtuvo en GitHub Actions al abrir el pull request #1. Ejecución #1: job *Tests unitarios* en rojo en Python 3.10 y 3.12 con `4 failed, 71 passed, 18 deselected`; *Construcción* y *Tests de integración* en verde.

### Casos funcionales manuales
Los casos CP-01 a CP-12 se ejecutaron con `python main.py`. Todos se comportaron según lo esperado salvo CP-11 y CP-12, en los que el mensaje de error era incorrecto (ver fallo 2).

---

## Fallos detectados

### Fallo 1: la ventana de la media/mediana incluía la fila vacía
- **Módulo**: `src/data/preprocessor.py`, función `fill_missing_values`.
- **Detectado por**: pruebas unitarias `TestFillMissingValues` (4 pruebas).
- **Descripción**: la documentación indica que el hueco se rellena con la media o mediana de los N registros anteriores. Sin embargo, `rolling(window=N)` se calculaba sobre la propia columna, de modo que la ventana incluía la fila vacía y solo se usaban N − 1 registros anteriores.
- **Ejemplo**: con `Real = [10, 20, 30, NaN]` y ventana 2 se esperaba (20 + 30) / 2 = **25**, pero se obtenía **30**. Con ventana 1 el relleno fallaba siempre con "No se han podido rellenar todos los valores inexistentes".
- **Corrección**: se calcula la ventana sobre la serie desplazada una posición (`cleaned_df["Real"].shift(1)`).
- **Verificación**: ejecución #2 de GitHub Actions en verde.

### Fallo 2: mensaje de error engañoso en `main.py`
- **Módulo**: `src/main.py`, función `main`.
- **Detectado por**: casos manuales CP-11 (datos insuficientes) y CP-12 (tamaño de train no numérico).
- **Descripción**: el bloque `except` de `main()` captura los errores de todas las fases (importación, preprocesado, separación y modelos), pero el mensaje siempre decía "Error durante la importación". Por ejemplo, al pedir más filas de las disponibles se mostraba "Error durante la importación: No hay suficientes datos", aunque el fichero se había importado correctamente.
- **Corrección**: el mensaje pasa a ser "Error durante la ejecución". Se automatizaron los dos casos manuales en `tests/test_integracion.py`.
- **Verificación**: primero se subieron las pruebas, y la ejecución #3 falló con `3 failed, 16 passed` en *Tests de integración*. Después se subió la corrección, y la ejecución #4 terminó en verde.

---

## Ronda final de pruebas

### Pruebas automatizadas
```text
$ pytest --cov=src --cov-report=term
...
Name                        Stmts   Miss  Cover
-----------------------------------------------
src\data\importer.py           42      4    90%
src\data\preprocessor.py       25      0   100%
src\data\splitter.py           13      0   100%
src\main.py                   136     15    89%
src\metrics\evaluation.py      13      0   100%
src\models\arima_model.py      16      0   100%
src\models\sma_model.py        17      0   100%
-----------------------------------------------
TOTAL                         262     19    93%
94 passed in 5.41s
```

| Fichero | Pruebas | Resultado |
|---|---|---|
| `test_importer.py` | 14 | ✔ |
| `test_preprocessor.py` | 18 | ✔ |
| `test_splitter.py` | 12 | ✔ |
| `test_sma_model.py` | 10 | ✔ |
| `test_arima_model.py` | 11 | ✔ |
| `test_evaluation.py` | 10 | ✔ |
| `test_integracion.py` | 6 | ✔ |
| `test_datos_reales.py` | 13 | ✔ |
| **Total** | **94** (75 unitarias + 19 integración) | **✔ 100 %** |

Las líneas sin cubrir de `main.py` corresponden a ramas de reintento del menú interactivo ya verificadas manualmente (CP-07, CP-09, CP-10).

### Casos funcionales manuales
| ID | Resultado obtenido | Estado |
|---|---|---|
| CP-01 | 114 048 registros, 0 huecos, train 2016 / test 288. SMA: MAE 4750,6, RMSE 5161,0, MAPE 15,37 %. ARIMA: MAE 8073,4, RMSE 9441,3, MAPE 23,00 %. "SMA presenta el menor RMSE" | ✔ |
| CP-02 | "Error durante la ejecución: No se encuentra el archivo: …/no_existe.csv" | ✔ |
| CP-03 | "Error durante la ejecución: El archivo seleccionado no es un CSV válido." | ✔ |
| CP-04 | "Error durante la ejecución: El archivo CSV debe contener una columna llamada 'Real'." | ✔ |
| CP-05 | 3 filas eliminadas (96 → 93), SMA MAPE 11,60 %, ARIMA MAPE 10,18 % | ✔ |
| CP-06 | 0 huecos, 96 registros, SMA MAPE 11,20 %, ARIMA MAPE 11,80 % | ✔ |
| CP-07 | Ventana 1: "No se han podido rellenar todos los valores inexistentes…" y vuelta al menú; ventana 3: tratamiento correcto | ✔ |
| CP-08 | 0 huecos, SMA MAPE 11,34 %, ARIMA MAPE 12,08 % | ✔ |
| CP-09 | "El tamaño de la ventana debe ser positivo." y vuelta al menú; segundo intento correcto | ✔ |
| CP-10 | "Opción no válida. Inténtalo de nuevo." y vuelta al menú | ✔ |
| CP-11 | "Error durante la ejecución: No hay suficientes datos. Disponibles: 96, necesarios: 114" | ✔ |
| CP-12 | "Error durante la ejecución: invalid literal for int() with base 10: 'abc'" | ✔ |

---

## Resultados con los datasets reales de REE

### Calidad de los datos
| Dataset | Registros | Periodo | Huecos en `Real` |
|---|---|---|---|
| `Dataset_Prevision_Demanda.csv` | 114 048 | 01/01/2025 – 31/01/2026, cada 5 min | 0 |
| `Dataset_Optimizacion_Demanda.csv` | 201 312 | 01/01/2025 – 30/11/2026, cada 5 min | 0 |

La prueba de rango detectó **100 registros con demanda inferior a 15 000 MW**. Todos son del **28/04/2025 entre las 11:35 y las 19:50**, lo que coincide con el apagón de la península ibérica. No es un error del sistema sino un evento real. La prueba se ha convertido en un control de calidad que falla si aparecen valores anómalos en cualquier otro día.

### Rendimiento de los modelos
Entrenamiento con los últimos 7 días (2016 registros) y prueba sobre las 6 horas siguientes (72 registros):

| Dataset | SMA (ventana 24) | ARIMA(5,1,0) | Previsión de REE |
|---|---|---|---|
| Previsión | MAPE 6,31 % (MAE 2050,5, RMSE 2339,5) | MAPE 6,16 % | MAPE 0,86 % |
| Optimización | MAPE 6,82 % | MAPE 7,17 % | MAPE 0,87 % |

Con un horizonte de 24 horas el error crece: SMA 11,5–20,5 % y ARIMA 11,6–24,8 % de MAPE, frente al 1 % de la previsión oficial. Los modelos SMA y ARIMA son recursivos, por lo que tienden a una línea casi plana y no reproducen el ciclo diario de la demanda. Esto justifica las historias pendientes del Product Backlog orientadas a mejorar los modelos y su visualización.

---

## Ejecuciones de la integración continua
| # | Commit | Resultado | Comentario |
|---|---|---|---|
| 1 | Añadir workflow de CI | ✘ | Detecta el fallo 1 (4 pruebas unitarias en rojo en 3.10 y 3.12) |
| 2 | Corregir la ventana del relleno por media/mediana | ✔ | Todas las pruebas en verde |
| 3 | Pruebas del mensaje de error de main.py | ✘ | Las nuevas pruebas detectan el fallo 2 (3 pruebas de integración en rojo) |
| 4 | Corregir el mensaje de error genérico de main.py | ✔ | Todas las pruebas en verde |
| 5 | CI: lanzar solo con cambios en src/ y tests/ y actualizar las acciones a v7 | ✔ | Sin avisos de Node.js 20 obsoleto |
| 6 | Añadir el plan de pruebas y el informe de resultados | ✔ | Commit de documentación |
| 7 | Actualizar el README con las pruebas y la integración continua | ✔ | Commit de documentación |

Las ejecuciones #6 en adelante corresponden a commits que solo cambian documentación. Aun así se lanzan porque, en un pull request, el filtro `paths` se evalúa sobre todos los cambios del PR, que incluyen `src/` y `tests/`. En un push directo a `main` o `develop`, un cambio solo de documentación no lanza el workflow.

Enlace a las ejecuciones: <https://github.com/samugo2005/TaigaP4/actions/workflows/ci.yml>

---

## Conclusiones
- Todas las funcionalidades implementadas superan las pruebas positivas y negativas definidas en el plan.
- Las pruebas automatizadas detectaron un fallo funcional que había pasado desapercibido en el primer incremento: el relleno por ventana temporal no usaba los N registros indicados.
- Las pruebas manuales detectaron un fallo de usabilidad en los mensajes de error, que se ha automatizado para evitar regresiones.
- Con la CI, cualquier cambio en `src/` o `tests/` se valida automáticamente antes de integrarse en `main`.
