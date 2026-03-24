import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib # Asegúrate de importar matplotlib

# ---- LÍNEAS NUEVAS A PROBAR ----
# Intenta cambiar el backend de Matplotlib
# Si uno no funciona (ej. TkAgg), prueba 'QtAgg' o 'agg'
try:
    matplotlib.use('TkAgg') # Opcional: Esto intenta forzar un backend conocido
except Exception as e:
    print(f"Error al establecer el backend: {e}")
# --------------------------------

# 1. Parámetros de la descarga
TICKER = 'MSFT'  # Microsoft Corporation (puedes cambiarlo)
PERIODO = '5y'   # Últimos 5 años de datos

print(f"Descargando datos históricos para {TICKER}...")

# 2. Descarga de datos
datos = yf.download(TICKER, period=PERIODO)

# SOLUCIÓN: Usamos la columna 'Close' en lugar de 'Adj Close'
precios = datos['Close'] 

# 3. Cálculo de Rendimientos (Cambio Porcentual)
rendimientos = precios.pct_change().dropna() 

"""
# 4. Análisis Estadístico y Visualización
print("\n--- Estadísticas de Rendimientos Diarios de", TICKER, "---")
print(rendimientos.describe()) 
"""

# ... (código previo)

# 4. Análisis Estadístico y Visualización
print("\n--- ¡AQUÍ ESTÁ LA TABLA! ---")
print(rendimientos.describe()) 

# ... (código hasta el cálculo de rendimientos)

# Visualización: Gráfico de la serie de tiempo de los rendimientos
plt.figure(figsize=(12, 6))
rendimientos.plot(title=f'Rendimientos Diarios de {TICKER} ({PERIODO})')
plt.xlabel('Fecha')
plt.ylabel('Rendimiento Diario (%)')
plt.grid(True)
plt.tight_layout() # Asegura que todos los elementos se ajusten bien
plt.show()