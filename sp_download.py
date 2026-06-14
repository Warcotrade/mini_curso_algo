import yfinance as yf

# Descargar datos del SPY del último día
spy = yf.download("SPY", period="1d")

# Mostrar datos
print(spy)

# Guardar en CSV
spy.to_csv('spy_data.csv')
print("\n✅ Datos guardados en spy_data.csv")
