# Clase 10: ¿el tránsito ensucia el aire? Tres Cruces, junio de 2024

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

GRAFICOS = Path(__file__).parent / "graficos"
GRAFICOS.mkdir(exist_ok=True)

URL = "https://raw.githubusercontent.com/DavytJ/Introduccion-a-la-ciencia-de-datos/main/clases/clase10/transito_aire_junio2024.csv"
aire = pd.read_csv(URL, parse_dates=["hora"])

# Me quedo con Tres Cruces, ordenada por hora
tc = aire[aire["estacion"] == "Tres Cruces"].sort_values("hora").copy()
tc["h"] = tc["hora"].dt.hour

# Correlación del tránsito con cada contaminante
print(tc["transito"].corr(tc["no2"]))
print(tc["transito"].corr(tc["pm25"]))

# El día típico: promedio de cada hora del día
perfil = tc.groupby("h")[["transito", "no2", "pm25"]].mean()
print(perfil)

fig, axes = plt.subplots(3, 1, figsize=(8, 8), sharex=True)
axes[0].plot(perfil.index, perfil["transito"])
axes[0].set_ylabel("Vehículos por hora")
axes[1].plot(perfil.index, perfil["no2"])
axes[1].set_ylabel("NO2 (µg/m³)")
axes[2].plot(perfil.index, perfil["pm25"])
axes[2].set_ylabel("PM2.5 (µg/m³)")
axes[2].set_xlabel("Hora del día")
axes[0].set_title("Tres Cruces, junio de 2024: promedio de cada hora")
plt.savefig(GRAFICOS / "dia_tipico.png")
plt.show()

# NO2 de ahora contra el tránsito de 1, 2 y 3 horas antes
# shift(1) corre la columna una fila: cada hora queda con el tránsito de la anterior
for k in [0, 1, 2, 3]:
    print(k, tc["no2"].corr(tc["transito"].shift(k)))
