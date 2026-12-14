# Revisión de la documentación del proyecto

## Objetivo

Revisar la documentación del proyecto para detectar información incompleta, desactualizada o incorrecta y comprobar que se corresponde con las funcionalidades desarrolladas. 

---

## Documentación revisada

Se revisaron los siguientes documentos:

- README.md
- Historias de usuario y criterios de aceptación.
- Documentación de la arquitectura del sistema.
- Diagramas elaborados durante el desarrollo, cuando corresponda.
- Documentación técnica de módulos.
- Documentación de investigación de modelos y métricas.

---

## Incidencias detectadas

### README

Inicialmente, el README no incluía información suficiente sobre la instalación, ejecución y dependencias del proyecto.
Para solucionarlo, se completaron las instrucciones de instalación y ejecución, se incorporaron las tecnologías utilizadas y se actualizó la estructura de los directorios.

### Arquitectura

La estructura documentada inicialmente no recogía todos los módulos incorporados durante el desarrollo. 
Se actualizó para incluir los siguientes archivos en src:
- data/importer.py
- data/preprocessor.py
- data/splitter.py
- models/sma_model.py
- models/arima_model.py
- metrics/evaluation.py

También se documentó la función de cada módulo dentro del sistema.

---

### Modelos predictivos

La documentación inicial no describía los modelos predictivos implementados.

Se incorporó información sobre los modelos SMA y ARIMA, explicando su funcionamiento, ventajas, limitaciones y motivos de su elección.

---

### Métricas

Las métricas utilizadas para evaluar las predicciones no estaban suficientemente documentadas.

Se añadieron explicaciones de MAE, RMSE y MAPE, indicando qué mide cada una y cómo se utilizan para comparar el rendimiento de los modelos.

---

## Correspondencia entre documentación y código

Se revisó la relación entre las funcionalidades descritas y los módulos desarrollados. 
| Funcionalidad | Implementación |
|--------------|---------------|
| Importación de archivos CSV | data/importer.py |
| Preprocesado de datos | data/preprocessor.py |
| Separación temporal | data/splitter.py |
| Predicción mediante SMA | models/sma_model.py |
| Entrenamiento y predicción mediante  ARIMA | models/arima_model.py |
| Evaluación de los modelos | metrics/evaluation.py |
| Coordinación del sistema | main.py |

Además se incorporaron archivos __init__.py en los directorios data, models y metricas para identificarlos explícitamente como paquetes Python y facilitar la organización del proyecto.
La revisión permitió comprobar que las funcionalidades documentadas tienen correspondencia en los módulos desarrollados.

---

## Conclusión

La revisión permitió completar los apartados que faltaban y actualizar la documentación para ajustarla al estado actual del proyecto. Con estas modificaciones, la información resulta más clara y facilita la comprensión de la estructura y funcionamiento del sistema.

