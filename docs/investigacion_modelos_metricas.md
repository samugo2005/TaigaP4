# Tarea 18: Investigación de algoritmos y métricas predictivas

## Librerías seleccionadas

### 1. Statsmodels
- **Importación:** `from statsmodels.tsa.arima.model import ARIMA`
- **Ventajas:**
  - Especializada en series temporales.
  - Incluye ARIMA.
  - Incluye Holt-Winters.
  - Muy usada en investigación.
- **Desventajas:**
  - Curva de aprendizaje mayor.
  - Más lenta con datasets grandes.

### 2. Scikit-Learn
- **Importación:** `from sklearn.linear_model import LinearRegression`
- **Ventajas:**
  - Muy sencilla.
  - Excelente documentación.
  - Fácil integración.
- **Desventajas:**
  - No está diseñada específicamente para series temporales.
  - Hay que crear variables temporales manualmente.

## Algoritmos investigados

### Regresión Lineal
- **Predice:** `Y = aX + b`
- **Ventaja:** muy simple.
- **Desventaja:** capta mal estacionalidades.

### SMA (Simple Moving Average)
- **Predicción:** media de los últimos N valores.
- **Ventaja:** muy rápida.
- **Desventaja:** no captura tendencias.

### ARIMA
- **Componentes:** AR (autorregresivo), I (diferenciación), MA (media móvil).
- **Ventaja:** muy preciso para series temporales.
- **Desventaja:** necesita ajuste de parámetros.

## Métricas de evaluación
- **MAE:** error absoluto medio (`mean_absolute_error(real, pred)`).
- **RMSE:** raíz del error cuadrático medio (`root_mean_squared_error(real, pred)` o `np.sqrt(mean_squared_error(real, pred))`).
- **MAPE:** porcentaje de error (`np.mean(np.abs((real - pred) / real)) * 100`, cuidando valores `real == 0`).
