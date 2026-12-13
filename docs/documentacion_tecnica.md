# Elaboración y actualización de documentación técnica

---

## Objetivo
El presente documento describe la arquitectura, funcionamiento interno y consideraciones de mantenimiento del sistema de predicción de demanda eléctrica, con el objetivo de facilitar su comprensión y desarrollo futuro.

---

## Arquitectura del sistema
El sistema presenta una arquitectura modular distribuida en componentes especializados.
Cada módulo tiene una responsabilidad específica,  lo que facilita el mantenimiento, la reutilización del código y la incorporación de nuevas funcionalidades.
```text
CSV -> Importación ->Preprocesado ->Separación Train/Test ->Modelos Predictivos ->Evaluación ->Resultados
```
---

## Estructura de módulos

### main.py
Archivo principal de entrada a la aplicación. Se encarga de controlar el flujo general del programa solicitando información al usuario y coordinando la ejecución del resto de módulos. Muestra el resultado por pantalla.
La aplicación se ejecutará desde el directorio src mediante:
```bash
cd src
python main.py
```

### data/importer.py
Módulo encargado de importar archivos CSV, detectando automáticamente los separadores y probando distintas codificaciones. Valida el formato y los encabezados y comprueba la existencia de la columna Real. Adicionalmente, convierte los datos de carácter numérico y temporal a los tipos adecuados y gestiona posibles errores durante la importación.

### data/preprocessor.py
Módulo encargado de detectar y gestionar los valores inexistentes del dataset. Permite eliminar las filas con valores nulos en la columna Real, o bien, sustituir dichos valores mediante la media o la mediana de una ventana temporal o valor constante introducido por el usuario. Además, valida los parámetros introducidos y gestiona los posibles errores durante el preprocesado.

### data/splitter.py
Módulo encargado de dividir el dataset en conjuntos de entrenamiento y prueba siguiendo el orden temporal de los registros. Permite configurar el tamaño de los conjuntos de entrenamiento y prueba, verificando previamente que el dataset dispone de suficientes registros para realizar la separación. Si existe la columna Hora, los registros se ordenan cronológicamente antes de realizar la separación.

### metrics/evaluation.py
Módulo encargado de evaluar, mediante las métricas MAE, RMSE y MAPE, la precisión de los modelos predictivos. Permite calcular los errores entre los valores reales y las predicciones obtenidas, facilitando así la comparación de los modelos SMA y ARIMA. Durante el cálculo de MAPE, se excluyen observaciones cuyo valor real es 0 para evitar divisiones por dicho número. De ser todos los valores 0, la función devolvería NaN. 

### models/arima_model.py
Módulo encargado del entrenamiento y generación de predicciones implementando el modelo ARIMA y empleando la librería Statsmodels. Permite configurar los parámetros del modelo y seleccionar la columna de datos. Posteriormente, valida los datos de entrada, entrena el modelo y genera predicciones futuras.

### models/sma_model.py
Módulo encargado de generar predicciones de la demanda eléctrica mediante el método SMA y empleando Python y Pandas. Al igual que en el modelo ARIMA, valida los parámetros de entrada y comprueba que existan suficientes datos para generar predicciones. Emplea una ventana temporal configurable y un procedimiento recursivo que incorpora cada predicción al historial para calcular las siguientes. 

### Archivos  __init__.py 
Los directorios data/, models/ y metrics/ contienen un archivo __init__.py que permite identificarlos explícitamente como paquetes de Python, facilitando la organización del código y la importación de funciones entre los distintos módulos del sistema.

---

## Funcionamiento de la aplicación
1. Introducir la ruta del archivo CSV.
2. Revisar la previsualización de los datos.
3. Detectar posibles valores inexistentes.
4. Aplicar el método de tratamiento seleccionado, en caso de existir valores faltantes.
5. Definir el tamaño de los conjuntos de entrenamiento y prueba.
6. Entrenar los modelos SMA y ARIMA.
7. Generar predicciones.
8. Evaluar los modelos mediante MAE, RMSE y MAPE.
9. Comparar los resultados obtenidos.

---

## Dependencias
El sistema utilizará las siguientes librerías:
•	Pandas: empleada para la lectura, manipulación y preprocesado de datos mediante estructuras de DataFrame; además de utilizarse para preparar los datos utilizados por los modelos predictivos.
•	NumPy: encargado de las operaciones numéricas.
•	Statsmodels: empleado por el método ARIMA.
•	Scikit-learn: utilizado para obtener métricas de evaluación.

---

## Mantenimiento
La estructura modular facilita la modificación de componentes, minimizando el impacto de los cambios sobre el resto del sistema.

### Añadir nuevos modelos
Para incorporar nuevos modelos predictivos, en primer lugar, se necesitará crear un nuevo archivo dentro de models/. A continuación, tras añadir las librerías necesarias, se implementarán las funciones de entrenamiento y predicción y se importarán en main.py. Finalmente, se añadirá la evaluación mediante las métricas existentes.

### Añadir nuevas métricas
Para incorporar métricas, se accederá a metrics/evaluation.py y se creará la función correspondiente. Acto seguido, se importará esta función al main.py y se mostrará el nuevo resultado en el bloque de evaluación.

### Añadir nuevos métodos de preprocesado
Para incorporar nuevos tratamientos de valores inexistentes, se implementará la función en data/preprocessor.py. Tras añadir una nueva opción al menú de manage_missing_values(), se validará el funcionamiento.

### Pruebas y validación
Cualquier modificación del código deberá acompañarse de las pruebas necesarias para comprobar que no afecta al funcionamiento del resto de componentes. 
Las pruebas deberán contemplar:
-	Importación de archivos CSV válidos e inválidos
-	Detección y gestión de valores inexistentes.
-	Separación temporal de los conjuntos de entrenamiento y prueba.
-	Entrenamiento y obtención de predicciones con SMA y ARIMA.
-	Evaluación de los modelos mediante MAE, RMSE y MAPE.

---

## Posibles mejoras
A partir del análisis del funcionamiento del sistema y de las limitaciones de los modelos implementados, se han identificado distintas mejoras a incorporar en futuras versiones del proyecto.
-	**Incorporación de modelos SARIMA (Seasonal ARIMA)**: consideraría patrones estacionales en la demanda eléctrica que el modelo ARIMA actual no contempla explícitamente, como las variaciones que se repiten diariamente o semanalmente.
-	**Ajuste automático de parámetros ARIMA**: en lugar de depender exclusivamente de valores preestablecidos, se seleccionarían las configuraciones adecuadas de los parámetros mediante procesos de búsqueda y validación temporal.
-	**Incorporación de Holt Winters**: permitiría añadir un modelo basado en suavizado exponencial capaz de considerar tendencias y estacionalidades, ampliando las alternativas de predicción y facilitando la comparación con los modelos SMA y ARIMA ya implementados.
-	**Generación de gráficos de predicción**: permitiría representar visualmente los valores reales y predicciones obtenidas, facilitando la interpretación de resultados e identificación de errores. 
-	**Interfaz gráfica de usuario**: complementaría o sustituiría la interacción actual mediante la consola, facilitando la configuración de modelos, visualización de resultados e importación de archivos.
-	**Exportación de resultados a CSV**: permitiría guardar predicciones y métricas obtenidas en archivos CSV para su posterior consulta y utilización en otros análisis.

---

## Conclusión
La arquitectura modular empleada en el proyecto facilita la comprensión, mantenimiento y ampliación futura del sistema. La separación de responsabilidades entre módulos permite incorporar nuevos modelos predictivos y métricas de evaluación minimizando el impacto sobre el resto de la aplicación.

