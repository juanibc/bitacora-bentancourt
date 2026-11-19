# Clase 9: unir dos fuentes y gráficos por grupo
# En clase se unió ozono con PM2.5. Esos archivos no están en el repositorio
# del curso, así que hago lo mismo con NO2 y PM2.5 de la tabla de tránsito y aire.

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

GRAFICOS = Path(__file__).parent / "graficos"
GRAFICOS.mkdir(exist_ok=True)

URL = "https://raw.githubusercontent.com/DavytJ/Introduccion-a-la-ciencia-de-datos/main/clases/clase10/transito_aire_junio2024.csv"
aire = pd.read_csv(URL, parse_dates=["hora"])

# Dos tablas separadas, como si vinieran de dos archivos, sin las horas sin medición
no2 = aire[["estacion", "hora", "no2"]].dropna()
pm = aire[["estacion", "hora", "pm25"]].dropna()

print(len(no2), len(pm))
print(no2["estacion"].unique())
print(pm["estacion"].unique())

# Unir por estación y hora, quedándome solo con las filas que están en las dos
juntas = no2.merge(pm, on=["estacion", "hora"], how="inner")
print(len(juntas))
print(juntas["estacion"].value_counts())

# Gráfico 1: PM2.5 promedio por día, un color por estación
pm["dia"] = pm["hora"].dt.date
por_dia = pm.groupby(["estacion", "dia"])["pm25"].mean().reset_index()

fig, ax = plt.subplots(figsize=(9, 5))
for est in por_dia["estacion"].unique():
    parte = por_dia[por_dia["estacion"] == est]
    ax.plot(parte["dia"], parte["pm25"], label=est)
ax.set_title("PM2.5 promedio por día, junio de 2024")
ax.set_xlabel("Día")
ax.set_ylabel("PM2.5 (µg/m³)")
ax.legend()
fig.autofmt_xdate()
plt.savefig(GRAFICOS / "pm25_por_dia.png")
plt.show()

# Gráfico 2: caja de PM2.5 por estación
estaciones = sorted(pm["estacion"].unique())
fig, ax = plt.subplots(figsize=(8, 5))
ax.boxplot([pm[pm["estacion"] == e]["pm25"] for e in estaciones])
ax.set_xticks([1, 2, 3], estaciones)
ax.set_title("PM2.5 por estación, junio de 2024")
ax.set_ylabel("PM2.5 (µg/m³)")
plt.savefig(GRAFICOS / "pm25_caja.png")
plt.show()

# Gráfico 3: NO2 contra PM2.5 en las horas que tienen los dos
fig, ax = plt.subplots(figsize=(8, 5))
for est in juntas["estacion"].unique():
    parte = juntas[juntas["estacion"] == est]
    ax.scatter(parte["pm25"], parte["no2"], s=10, alpha=0.5, label=est)
ax.set_title("NO2 y PM2.5 en la misma hora")
ax.set_xlabel("PM2.5 (µg/m³)")
ax.set_ylabel("NO2 (µg/m³)")
ax.legend()
plt.savefig(GRAFICOS / "no2_vs_pm25.png")
plt.show()

print(pm.groupby("estacion")["pm25"].median())
print(juntas["no2"].corr(juntas["pm25"]))
