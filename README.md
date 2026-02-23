# 📊 Análisis Técnico de Acciones

Herramienta de análisis técnico profesional que descarga datos históricos de acciones y calcula indicadores técnicos clave con visualización multi-panel.

## Funcionalidades

- **Descarga de datos históricos** (3 meses, 6 meses o 1 año)
- **Medias Móviles Simples (SMA)** de 7 y 30 días
- **Medias Móviles Exponenciales (EMA)** personalizables
- **RSI (Relative Strength Index)** con período de 14 días
- **Detección de señales de trading:**
  - Golden Cross (cruce alcista)
  - Death Cross (cruce bajista)
  - Niveles de sobrecompra (RSI > 70)
  - Niveles de sobreventa (RSI < 30)
- **Visualización profesional de 3 paneles:**
  - Panel superior: Precio + SMAs con marcadores de cruces
  - Panel medio: Volumen con código de colores
  - Panel inferior: RSI con niveles de referencia

## Tecnologías

- Python 3.14.0
- **yfinance** - Descarga de datos financieros
- **pandas** - Manipulación de datos y series temporales
- **matplotlib** - Visualización de gráficos

## Instalación

```bash
pip install yfinance pandas matplotlib
```

## Uso

```bash
python analisis_tecnico.py
```

El programa solicitará:
1. **Ticker** de la acción (ej: AAPL, GOOGL, TSLA, NVDA)
2. **Período** de análisis (3mo, 6mo, 1y)

## Ejemplo de salida

### Análisis en texto

```
=== Análisis técnico: AAPL ===
Precio Actual: 269.04 $
Medias Móviles:
SMA 7: 262.85
SMA 30: 262.06
RSI (14): 49.37
Estado: Normal (no sobrecomprado/sobrevendido).
Señales:
No se ha detectado ninguna señal relevante.
```

### Visualización

Se genera automáticamente un archivo `Analisis_[TICKER].png` con:

- **Panel 1 (Precio):**
  - Línea de precio de cierre
  - SMA 7 días (línea discontinua)
  - SMA 30 días (línea discontinua gruesa)
  - Marcadores verdes (▲) en Golden Cross
  - Marcadores rojos (▼) en Death Cross

- **Panel 2 (Volumen):**
  - Barras de volumen
  - Verde: días con precio al alza
  - Rojo: días con precio a la baja

- **Panel 3 (RSI):**
  - Línea del RSI
  - Zona gris sombreada (30-70): rango normal
  - Línea roja en 70: nivel de sobrecompra
  - Línea verde en 30: nivel de sobreventa
  - Línea gris en 50: punto neutral

## Indicadores Técnicos

### SMA (Simple Moving Average)
Promedio móvil simple de los últimos N días. Suaviza las fluctuaciones de precio para identificar tendencias.

### EMA (Exponential Moving Average)
Media móvil que da más peso a los precios recientes, reaccionando más rápido a cambios.

### RSI (Relative Strength Index)
Oscilador de momentum que mide la velocidad y magnitud de cambios de precio:
- **0-30:** Sobreventa (posible rebote alcista)
- **30-70:** Rango neutral
- **70-100:** Sobrecompra (posible corrección bajista)

### Señales de Trading

**Golden Cross:** SMA corto cruza por encima de SMA largo
- Indica inicio de tendencia alcista
- Señal de compra

**Death Cross:** SMA corto cruza por debajo de SMA largo
- Indica inicio de tendencia bajista
- Señal de venta

## Estructura del proyecto

```
analisis-tecnico/
├── analisis_tecnico.py    # Programa principal
├── README.md              # Este archivo
└── Analisis_*.png         # Gráficos generados
```

## Funciones principales

```python
descargar_datos(ticker, periodo)         # Descarga datos históricos
calcular_sma(datos, ventana)             # Calcula SMA
calcular_ema(datos, ventana)             # Calcula EMA
calcular_rsi(datos)                      # Calcula RSI (período 14)
identificar_señales(datos)               # Detecta señales de trading
graficar_analisis(datos, ticker)         # Genera visualización
```

## Aprendizajes

- Trabajo con series temporales en pandas
- Cálculo de indicadores técnicos desde cero
- Visualización multi-panel con matplotlib
- Detección de patrones y señales en datos financieros
- Manejo de DatetimeIndex y operaciones con fechas

## Ejemplo de uso avanzado

Para modificar períodos de SMA o RSI, edita las llamadas a las funciones:

```python
# SMAs personalizadas
sma_20 = calcular_sma(datos, ventana=20)
sma_50 = calcular_sma(datos, ventana=50)

# RSI con período diferente (modifica dentro de la función)
# Cambiar window=14 por el período deseado
```

## Mejoras futuras

- [ ] MACD (Moving Average Convergence Divergence)
- [ ] Bandas de Bollinger
- [ ] Volumen relativo
- [ ] Backtesting de estrategias
- [ ] Exportar análisis a CSV/Excel
- [ ] Comparación multi-ticker
- [ ] Alertas automáticas por email


**Desarrollado como aprendizaje de Python aplicado a finanzas cuantitativas. Archivo README redactado con IA mediante revisión humana.**
