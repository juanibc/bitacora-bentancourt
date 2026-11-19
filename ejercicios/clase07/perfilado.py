# Clase 7: perfilado y estadística básica
# En clase se hizo con los datos de ozono. Ese archivo no está en el
# repositorio del curso, así que hago los mismos pasos con la tabla de
# tránsito y aire de junio de 2024.

import pandas as pd

URL = "https://raw.githubusercontent.com/DavytJ/Introduccion-a-la-ciencia-de-datos/main/clases/clase10/transito_aire_junio2024.csv"
aire = pd.read_csv(URL, parse_dates=["hora"])

# Cómo es la tabla
aire.info()
print(aire.head())

# Estaciones
print(aire["estacion"].unique())

# Faltantes por columna
print(aire.isna().sum())

# Filas repetidas enteras
print(aire.duplicated().sum())

# El identificador es estación + hora: ¿se repite?
print(aire.duplicated(subset=["estacion", "hora"]).sum())

# Media, mediana y percentil 95 del PM2.5 por estación
print(aire.groupby("estacion")["pm25"].mean())
print(aire.groupby("estacion")["pm25"].median())
print(aire.groupby("estacion")["pm25"].quantile(0.95))

# Qué pasa si se cuelan 10 valores erróneos de 500 en Tres Cruces
tc = aire[aire["estacion"] == "Tres Cruces"]["pm25"].dropna()
tc_con_errores = pd.concat([tc, pd.Series([500] * 10)])
print(tc.mean(), tc_con_errores.mean())
print(tc.median(), tc_con_errores.median())
print(tc.quantile(0.95), tc_con_errores.quantile(0.95))
