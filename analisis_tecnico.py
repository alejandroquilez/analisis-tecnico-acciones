import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt



def descargar_datos(ticker, periodo):
    datos = yf.Ticker(ticker).history(period = periodo)
    return datos

def calcular_sma(datos, ventana):
    sma = datos['Close'].rolling(window = ventana).mean()
    
    
    return sma

def calcular_ema(datos, ventana): 
    ema = datos['Close'].ewm(span = ventana, adjust = False).mean()
    datos[f'ema_{ventana}'] = ema
    
    return datos

def calcular_rsi(datos):
    cambios = datos['Close'].diff()
    
    ganancias = cambios.where(cambios > 0, 0)
       
    perdidas = -cambios.where(cambios < 0, 0)

        
            
    avg_ganancias = ganancias.rolling(window = 14).mean()
    avg_perdidas = perdidas.rolling(window = 14).mean()
    
    if avg_perdidas.any() == 0:
        print ("No se puede calcular el RSI.")
        rs = avg_ganancias / avg_perdidas
        rsi = 100 - (100/(1 + rs))
        
        return rsi
    else: 
        rs = avg_ganancias / avg_perdidas
        rsi = 100 - (100/(1 + rs))
        
        return rsi
    
def identificar_señales(datos):
    
    sma_7 = calcular_sma(datos = datos, ventana = 7)
    datos['SMA_7'] = sma_7
    sma_30 = calcular_sma(datos = datos, ventana = 30)
    datos['SMA_30'] = sma_30
    
    golden_cross = (datos['SMA_7'].iloc[-1] > datos['SMA_30'].iloc[-1]) & (datos['SMA_7'].iloc[-2] <= datos['SMA_30'].iloc[-2])
    death_cross = (datos['SMA_7'].iloc[-1] < datos['SMA_30'].iloc[-1]) & (datos['SMA_7'].iloc[-2] >= datos['SMA_30'].iloc[-2])
    
    rsi = calcular_rsi(datos = datos)
    rsi_actual = rsi.iloc[-1]
    rsi_sobrecomprado = (rsi_actual > 70)
    rsi_sobrevendido = (rsi_actual < 30)
    
    precio_actual = datos['Close'].iloc[-1]
    
    resumen_señales = {
      "golden_cross": bool(golden_cross),
        'death_cross': bool(death_cross),
       'rsi_sobrecomprado': bool(rsi_sobrecomprado),
        'rsi_sobrevendido': bool(rsi_sobrevendido),
        'rsi_valor': rsi_actual,
        'precio_actual': datos['Close'].iloc[-1],
        'sma_7_actual': sma_7.iloc[-1],
        'sma_30_actual': sma_30.iloc[-1]
   }
    
    return resumen_señales


def graficar_analisis (datos, ticker):
    
    rsi = calcular_rsi(datos = datos)
    sma_7 = calcular_sma(datos = datos, ventana = 7)
    datos['SMA_7'] = sma_7
    sma_30 = calcular_sma(datos = datos, ventana = 30)
    datos['SMA_30'] = sma_30
    
    golden_cross_serie = (datos['SMA_7'] > datos['SMA_30']) & (datos['SMA_7'].shift(1) <= datos['SMA_30'].shift(1))
    death_cross_serie = (datos['SMA_7'] < datos['SMA_30']) & (datos['SMA_7'].shift(1) >= datos['SMA_30'].shift(1))

    
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 10), gridspec_kw={'height_ratios': [3, 1, 1.5]})
    
    ax1.plot(datos.index, datos['Close'], label = 'Precio')
    ax1.plot(datos.index, datos['SMA_7'], linestyle = '--', label = 'SMA semanal')
    ax1.plot(datos.index, datos['SMA_30'], linestyle = '--', linewidth = 2, label = 'SMA mensual')


    
    ax1.scatter(datos[golden_cross_serie].index, 
                datos[golden_cross_serie]['Close'], 
                marker='^', color='g', s=200, label='Golden Cross', zorder=5)
    
    ax1.scatter(datos[death_cross_serie].index, 
                datos[death_cross_serie]['Close'], 
                marker='v', color='r', s=200, label='Death Cross', zorder=5)  
        
        
    
    ax1.set_title(f'Análisis Técnico: {ticker}', fontsize=16)
    ax1.set_ylabel('Precio ($)', fontsize=12)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    precio_subio = datos['Close'] > datos['Close'].shift(1)
    c = ['green' if subio else 'red' for subio in precio_subio]
        
    ax2.bar(datos.index, datos['Volume'], color = c, alpha = 0.6)
    ax2.set_ylabel('Volumen', fontsize=12)
    ax2.grid(True, alpha=0.3)
    ax2.set_title('Volumen de movimientos')
    
    ax3.plot(datos.index, rsi, label = 'RSI')
    ax3.axhline(y = 70, color = 'r', label = 'Línea de sobrecomprado')
    ax3.axhline(y = 30, color = 'g', label = 'Línea de sobrevendido')
    ax3.axhline(y = 50, color = 'gray', label = 'Línea de neutro')
    
    ax3.fill_between(datos.index, 30, 70, alpha = 0.1, color = 'gray')
    
    ax3.set_ylabel('RSI', fontsize=12)
    ax3.set_xlabel('Fecha', fontsize=12)
    ax3.set_ylim(0, 100)
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    ax1.sharex(ax3)
    plt.setp(ax3.xaxis.get_majorticklabels(), rotation = 45)
    plt.tight_layout()
    plt.savefig(f'Analisis_{ticker}.png', dpi = 300, bbox_inches='tight')
    plt.show()
    
    
ticker = input("Introduzca un ticker (ej. GOOGL, AAPL, NVDA...):")
periodo = input("¿Período del análisis? (3mo/6mo/1y):")

datos = descargar_datos(ticker = ticker, periodo = periodo)

sma_7 = calcular_sma(datos = datos, ventana = 7)
sma_30 = calcular_sma(datos = datos, ventana = 30)

rsi = calcular_rsi(datos)

señales = identificar_señales(datos = datos)

print(f"=== Análisis técnico: {ticker} ===")
print(f"Precio Actual: {señales['precio_actual']:.2f} $")
print("Medias Móviles:")
print(f"SMA 7: {señales['sma_7_actual']:.2f}")
print(f"SMA 30: {señales['sma_30_actual']:.2f}")
print(f"RSI (14): {señales['rsi_valor']:.2f}")

if señales['rsi_valor'] > 70:
    print("Estado: Sobrecomprado")
elif señales['rsi_valor'] > 70:
    print("Estado: Sobrevendido")
else: 
    print("Estado: Normal (no sobrecomprado/sobrevendido).")
    
print("Señales:")

if bool(señales['golden_cross']) == True:
    print("Golden cross detectada: recomendación de compra.")
elif bool(señales['death_cross']) == True:
    print("Death cross detectada: recomendación de no comprar.")
else: 
    print("No se ha detectado ninguna señal relevante en los últimos días.")
    
graficar_analisis(datos = datos, ticker = ticker)

