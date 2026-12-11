# Predicción de demanda eléctrica y generación renovable

--------------------------------------------------------------------------------------------------------
## Descripción

El objetivo del proyecto es desarrollar una aplicación para la predicción de la demanda eléctrica utilizando datos históricos proporcionados por REE. El sistema integra las distintas etapas de un proceso de análisis predictivo, incluyendo la importación y preparación de datos, la separación en conjuntos de entrenamiento y prueba, el entrenamiento de modelos de series temporales y la evaluación de su precisión mediante métricas estándar. De este modo, la aplicación permite estimar la evolución futura de la demanda eléctrica y comparar el rendimiento de distintos modelos predictivos. 
--------------------------------------------------------------------------------------------------------
## Funcionalidades
### Importación de datos
•	Carga de archivos CSV.
•	Detección automática de encabezados.
•	Conversión automática de tipos de datos.
•	Visualización de las primeras filas del dataset.
•	Manejo de errores de importación.
### Preprocesado de datos
•	Detección automática de valores inexistentes.
•	Eliminación de filas con valores inexistentes.
•	Sustitución vía media de ventana temporal.
•	Sustitución vía mediana de ventana temporal.
•	Sustitución mediante un valor constante introducido por el usuario.
•	Confirmación de operaciones realizadas.
•	Validación de errores durante el tratamiento de datos.
### División Train/Test
•	Ventanas configurables por el usuario.
•	División temporal de los datos.
•	Validación de disponibilidad suficiente de datos.
•	Visualización del tamaño de los conjuntos de entrenamiento y prueba.
### Modelos Predictivos
Se han implementado los modelos SMA(Simple Moving Average) y ARIMA(AutoRegressive Integrated Moving Average), los cuales son entrenados empleando exclusivamente el conjunto generado durante la separación temporal.
### Evaluación
Se emplean las métricas MAE(Mean Absolute Error), RMSE(Root Mean Squared Error) y MAPE(Mean Absolute Percentage Error) para evaluar los modelos a partir del conjunto de prueba.
El sistema mostrará de manera automática los resultados obtenidos para cada modelo, comparándolos con el fin de seleccionar cuál ofrece un menor error de predicción.
--------------------------------------------------------------------------------------------------------
## Estructura

TaigaP4/
│
├── .github/
│   └── workflows/
│       └── .gitkeep
│
├── docs/
│   ├── revision_documentacion.md
│   ├── investigacion_modelos_metricas.md
│   └── .gitkeep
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
│   └── .gitkeep
│
├── .gitignore
├── README.md
└── requirements.txt
--------------------------------------------------------------------------------------------------------
## Tecnologías

•	Python
•	Git
•	Github
•	Pandas
•	NumPy
•	Statsmodels
•	Scikit-learn
•	Visual Studio Code
--------------------------------------------------------------------------------------------------------
## Requisitos

Para poder ejecutar la aplicación será necesario disponer de:
-	Python 3.10 o superior
-	Pip instalado y configurado
-	Archivo CSV de datos de demanda eléctrica
Dependencias del proyecto:
-	Pandas
-	Numpy
-	Statsmodels
-	Scikit-learn
--------------------------------------------------------------------------------------------------------
## Instalación y ejecución

En primer lugar será necesario clonar el repositorio: 
git clone https://github.com/samugo2005/TaigaP4
Posteriormente se accederá a dicho repositorio ejecutando:
cd TaigaP4
Se instalarán las dependencias citadas anteriormente mediante el archivo requirements.txt que las contiene, empleando el comando pip install:
pip install -r requirements.txt
A continuación, para poder acceder al directorio fuente, será necesario trasladarse a la carpeta src, dentro de la cual se podrá ejecutar el programa contenido en main.py:
cd src
python main.py
--------------------------------------------------------------------------------------------------------
## Funcionamiento de la aplicación

La aplicación sigue un flujo secuencial que permite cargar datos históricos de demanda eléctrica, prepararlos para su análisis, entrenar modelos predictivos y evaluar su rendimiento.
Tras realizar los pasos detallados anteriormente, el sistema cargará el archivo CSV. De no existir o presentar errores, el programa devolverá una salida que informa del problema y cancelará la aplicación. No obstante, si el CSV es adecuado, se leerán los encabezados, convertirán los datos y mostrarán previsualizaciones de las primeras filas, además de información del dataset. 
Una vez cargados los datos, se procederá al análisis del dataset, a fin de detectar valores inexistentes (celdas vacías o NaN) y numerarlos, mostrando esta información en la terminal y pasando a la fase de preprocesado de datos. 
En esta etapa, el usuario seleccionará, desde la consola, el método a emplear para tratar dichos datos. Las opciones disponibles serán las ya citadas en las funcionalidades. Tras recibir la confirmación del usuario, el sistema mostrará una nueva previsualización de los datos y verificará que han desaparecido los valores inexistentes, pasando a la siguiente fase.
 Si no se detectan valores inexistentes durante el análisis inicial del dataset, el sistema continuará directamente con la separación temporal de los datos. 
Tras el preprocesado, se realizará la separación temporal del dataset. El usuario introducirá el tamaño de los conjuntos de entrenamiento y prueba, donde el primero contendrá los datos históricos empleados para construir el modelo y el segundo, los reservados para evaluar predicciones. Se comprobará la existencia suficiente de datos para realizar la operación y mostrarán el número de registros de cada conjunto.
Posteriormente, se procederá al entrenamiento de los modelos predictivos SMA y ARIMA. El modelo SMA genera predicciones empleando una media móvil simple, mientras que el modelo  ARIMA se entrena utilizando el conjunto de entrenamiento y considerando la evolución temporal de la serie.
Ambos modelos generarán una serie de predicciones que se mostrarán por pantalla y tendrán el mismo horizonte temporal que el conjunto de prueba. 
Dichas predicciones serán evaluadas empleando distintas métricas de precisión: MAE, RMSE, MAPE.
Finalmente, la aplicación comparará los resultados obtenidos para ambos modelos, tomando de referencia el valor del RMSE.
Podríamos concluir, por tanto, que el flujo de uso del programa sería el siguiente:
1º) Introducir la ruta del archivo CSV.
2º) Revisar la previsualización de los datos.
3º) Detectar posibles valores inexistentes.
4º) Aplicar el método de tratamiento deseado.
5º) Definir el tamaño de los conjuntos de entrenamiento y prueba.
6º) Entrenar los modelos SMA y ARIMA.
7º) Generar predicciones.
8º) Evaluar los modelos mediante MAE, RMSE y MAPE.
9º) Comparar los resultados obtenidos.
--------------------------------------------------------------------------------------------------------
## Modelos implementados
### SMA (Simple Moving Average)
Se trata de un modelo basado en la media móvil simple de una ventana temporal configurable. Se caracteriza por su sencilla implementación, bajo coste computacional y fácil interpretación; pero cuenta también con desventajas, como la falta de estacionalidad y la dificultad de modelar tendencias complejas. 
### ARIMA (AutoRegressive Integrated Moving Average)
Es un modelo estadístico ampliamente utilizado para el análisis y predicción de series temporales.  Su especificación en series temporales permite el modelado de las mismas a un alto nivel de precisión, pero conlleva a una mayor complejidad computacional, requiriendo un mayor ajuste de parámetros.
--------------------------------------------------------------------------------------------------------
## Métricas
### MAE(Mean Absolute Error) 
MAE=\frac{1}{n}\sum |y_i-\hat y_i| t.q. y_i=valor real
				\hat y_i=valor predicho
Error absoluto medio entre los valores reales y las predicciones.
### RMSE (Root Mean Squared Error)
RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2} t.q. y_i=valor real
							\hat y_i=valor predicho
							         n=número de observaciones
Se trata de la métrica principal para la comparación de modelos. Mide la desviación promedio de las predicciones respecto a los valores reales. Cuanto menor es el RMSE, mejor es la predicción.
### MAPE (Mean Absolute Percentage Error)
MAPE = (100/n) · Σ |(yi - ŷi)/yi| t.q. y_i=valor real
       ŷi=valor predicho
       n =número de observaciones
Indica el error medio como un porcentaje respecto al valor real.
--------------------------------------------------------------------------------------------------------
## Conclusión

Se ha desarrollado una aplicación para la predicción de la demanda eléctrica a partir de datos históricos. El sistema permite importar y preprocesar datos, generar predicciones mediante los modelos SMA y ARIMA y evaluar su precisión utilizando las métricas MAE, RMSE y MAPE. Además, la comparación de resultados permite identificar el modelo que ofrece un mejor rendimiento para los datos analizados.


