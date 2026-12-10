# Revisión de la documentación del proyecto

## Objetivo

Comprobar que toda la documentación generada durante el proyecto refleja correctamente las funcionalidades implementadas y detectar posibles inconsistencias, errores o información desactualizada.

---

## Documentación revisada

Se revisaron los siguientes documentos:

- README.md
- Historias de usuario
- Criterios de aceptación
- Diseño de la arquitectura
- Diagramas realizados durante el proyecto
- Documentación técnica de módulos

---

## Incidencias detectadas

### README

#### Situación inicial

La documentación no incluía:

- Instrucciones de instalación.
- Instrucciones de ejecución.
- Dependencias utilizadas.
- Estructura actual del proyecto.

#### Corrección realizada

Se añadieron:

- Tecnologías empleadas.
- Dependencias necesarias.
- Procedimiento de instalación.
- Procedimiento de ejecución.
- Estructura completa del proyecto.

---

### Arquitectura

#### Situación inicial

No aparecían los nuevos módulos implementados durante el desarrollo.

#### Corrección realizada

Se actualizó la estructura para incluir:

- data/importer.py
- data/preprocessor.py
- data/splitter.py
- models/sma_model.py
- models/arima_model.py
- metrics/evaluation.py

---

### Modelos predictivos

#### Situación inicial

No existía documentación específica sobre los modelos implementados.

#### Corrección realizada

Se añadieron descripciones de:

- SMA (Simple Moving Average)
- ARIMA

incluyendo ventajas, limitaciones y justificación de uso.

---

### Métricas

#### Situación inicial

Las métricas utilizadas no estaban documentadas.

#### Corrección realizada

Se añadieron explicaciones de:

- MAE
- RMSE
- MAPE

---

## Verificación de correspondencia con el software

| Funcionalidad | Implementación |
|--------------|---------------|
| Importación CSV | importer.py |
| Preprocesado | preprocessor.py |
| Separación temporal | splitter.py |
| Modelo SMA | sma_model.py |
| Modelo ARIMA | arima_model.py |
| Evaluación | evaluation.py |

Dentro de las carpetas models, metrics y data, se añadió __init__ para garantizar el correcto funcionamiento de los archivos que se encuentran en ellas. 
Se verificó que no existen funcionalidades descritas en la documentación que no estén implementadas.
Se comprobó que todas las funcionalidades descritas en la documentación se encuentran implementadas en el código fuente.

---

## Conclusión

Tras la revisión realizada, la documentación del proyecto refleja correctamente la implementación final del sistema y no se han detectado incoherencias entre los documentos y el software desarrollado.

