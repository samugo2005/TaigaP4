# Predicción de demanda eléctrica y generación renovable

## Descripción

Proyecto desarrollado en el marco de la práctica de
Ingeniería del Software. Su objetivo es desarrollar una
aplicación para crear, entrenar, visualizar y gestionar
modelos predictivos de series temporales.
Además, el sistema evalúa automáticamente el rendimiento de los modelos empleando técnicas estándar de precisión.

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
- Sustitución mediante media de ventana temporal.
- Sustitución mediante mediana de ventana temporal.
- Sustitución mediante un valor constante introducido por el usuario.
### Separación Train/Test
- División temporal de los datos.
- Ventanas configurables por el usuario.
- Validación de disponibilidad suficiente de datos.
### Modelos Predictivos
- Modelo de Media Móvil Simple (SMA).
- Modelo ARIMA.
### Evaluación
- MAE(Mean Absolute Error)
- RMSE(Root Mean Squared Error)
- MAPE(Mean Absolute Percentage Error)

## Estructura del proyecto
TaigaP4
- .github/workflows/: configuración de automatizaciones.
  - .gitkeep  
- docs/: documentación técnica.
- .gitkeep  
- src/: código fuente de la aplicación.
- tests/: pruebas del software.



## Tecnologías

- Python 3
- Git
- GitHub
- Pandas
- NumPy
- Statsmodels
- Scikit-learn

## Instalación y ejecución

Clonar el repositorio:
git clone <URL_DEL_REPOSITORIO>
Acceder al directorio del proyecto:

cd proyecto
Instalar las dependencias:

pip install pandas
pip install numpy
pip install statsmodels
pip install scikit-learn
Alternativamente:

pip install -r requirements.txt
