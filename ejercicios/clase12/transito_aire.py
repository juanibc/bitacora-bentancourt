# Clase 12: tránsito y calidad del aire, junio de 2024 (ejercicios 1 a 7)
# pip install pandas numpy matplotlib statsmodels

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

# Como en la consigna: que print() muestre todas las columnas
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Los gráficos se guardan en la carpeta graficos/
GRAFICOS = Path(__file__).parent / "graficos"
GRAFICOS.mkdir(exist_ok=True)

# Los datos, desde el repositorio del curso
URL = "https://raw.githubusercontent.com/DavytJ/Introduccion-a-la-ciencia-de-datos/main/clases/clase10/transito_aire_junio2024.csv"


# PREPARACIÓN (la de la consigna)

aire = pd.read_csv(URL, parse_dates=["hora"])
datos = aire.copy()

datos["h"] = datos["hora"].dt.hour
datos["tipo_dia"] = np.where(datos["hora"].dt.dayofweek >= 5, "fin de semana", "lunes a viernes")
datos["hora_pico"] = np.where(datos["h"].isin([7, 8, 9, 17, 18, 19]), "hora pico", "resto")
datos["franja"] = pd.cut(datos["h"], bins=[-1, 5, 11, 17, 23], labels=["madrugada", "mañana", "tarde", "noche"])
datos["transito_rel"] = datos["transito"] / datos.groupby("estacion")["transito"].transform("mean")
datos["transito_miles"] = datos["transito"] / 1000
datos["log_pm25"] = np.log(datos["pm25"])

por_franja = datos.groupby(["estacion", "franja"], observed=True)[["transito", "transito_rel", "no2", "pm25"]].mean().reset_index()
ESTACIONES = sorted(datos["estacion"].unique())

# Tres Cruces, solo las horas con NO2
tc = datos[(datos["estacion"] == "Tres Cruces") & datos["no2"].notna()].copy()
modelo_tc3 = smf.ols("no2 ~ transito_miles + pm25", data=tc).fit()


# EJERCICIO 1: faltantes

faltantes = datos[["transito", "no2", "pm25", "franja", "tipo_dia", "transito_rel", "log_pm25"]].isna().groupby(datos["estacion"]).sum()
print(faltantes)


# EJERCICIO 2: ¿está bien definida la hora pico?

semana_tc = datos[(datos["estacion"] == "Tres Cruces") & (datos["tipo_dia"] == "lunes a viernes")]
print(semana_tc.groupby("h")["transito"].mean())

# Gráfico con la hora pico de la consigna
por_hora = semana_tc.groupby(["h", "hora_pico"])["transito"].mean().reset_index()
colores = por_hora["hora_pico"].map({"hora pico": "#5C3A21", "resto": "lightgrey"})
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(por_hora["h"], por_hora["transito"], color=colores)
ax.set_title("Hora pico de la consigna, Tres Cruces, lunes a viernes")
ax.set_xlabel("Hora del día")
ax.set_ylabel("Vehículos por hora")
plt.savefig(GRAFICOS / "ej2_hora_pico_original.png")
plt.show()

# Variable nueva: según el gráfico, el tránsito es alto de 8 a 17
datos["mucho_transito"] = np.where(datos["h"].between(8, 17), "mucho tránsito", "resto")

semana_tc = datos[(datos["estacion"] == "Tres Cruces") & (datos["tipo_dia"] == "lunes a viernes")]
por_hora = semana_tc.groupby(["h", "mucho_transito"])["transito"].mean().reset_index()
colores = por_hora["mucho_transito"].map({"mucho tránsito": "#5C3A21", "resto": "lightgrey"})
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(por_hora["h"], por_hora["transito"], color=colores)
ax.set_title("Horas de 8 a 17, Tres Cruces, lunes a viernes")
ax.set_xlabel("Hora del día")
ax.set_ylabel("Vehículos por hora")
plt.savefig(GRAFICOS / "ej2_hora_pico_nueva.png")
plt.show()


# EJERCICIO 3: PM2.5 por franja horaria

fig, axes = plt.subplots(1, 3, figsize=(14, 4.5), sharey=True)
for ax, est in zip(axes, ESTACIONES):
    parte = por_franja[por_franja["estacion"] == est]
    ax.bar(parte["franja"].astype(str), parte["pm25"], color="#D4A373")
    ax.set_title(est)
axes[0].set_ylabel("PM2.5 promedio (µg/m³)")
fig.suptitle("PM2.5 por franja horaria")
fig.tight_layout()
plt.savefig(GRAFICOS / "ej3_pm25_por_franja.png")
plt.show()

print(por_franja[["estacion", "franja", "transito_rel", "pm25"]])


# EJERCICIO 4: agregar la franja al modelo

modelo_tc4 = smf.ols("no2 ~ transito_miles + pm25 + franja", data=tc).fit()
print(modelo_tc4.params)
print(modelo_tc3.rsquared)
print(modelo_tc4.rsquared)


# EJERCICIO 5: una variable binaria para la noche

print(modelo_tc4.summary())

tc["noche"] = np.where(tc["franja"] == "noche", 1, 0)
modelo_tc5 = smf.ols("no2 ~ transito_miles + pm25 + noche", data=tc).fit()
print(modelo_tc5.params)
print(modelo_tc5.rsquared)


# EJERCICIO 6: interacciones

COL_FRANJA = {"madrugada": "#0072B2", "mañana": "#E69F00", "tarde": "#009E73", "noche": "#CC79A7"}

fig, ax = plt.subplots(figsize=(8, 5))
for f in ["madrugada", "mañana", "tarde", "noche"]:
    parte = tc[tc["franja"] == f]
    ax.scatter(parte["transito_miles"], parte["no2"], s=15, alpha=0.6, color=COL_FRANJA[f], label=f)
    pendiente, ordenada = np.polyfit(parte["transito_miles"], parte["no2"], 1)
    print(f, pendiente)
    x = np.array([parte["transito_miles"].min(), parte["transito_miles"].max()])
    ax.plot(x, ordenada + pendiente * x, color=COL_FRANJA[f], linewidth=2)
ax.set_title("Tránsito y NO2 en Tres Cruces, por franja horaria")
ax.set_xlabel("Miles de vehículos por hora")
ax.set_ylabel("NO2 (µg/m³)")
ax.legend()
plt.savefig(GRAFICOS / "ej6_rectas_por_franja.png")
plt.show()

# La recta más empinada es la de la madrugada
tc["madrugada"] = np.where(tc["franja"] == "madrugada", 1, 0)
modelo_tc7 = smf.ols("no2 ~ transito_miles * madrugada", data=tc).fit()
print(modelo_tc7.params)
print(modelo_tc7.rsquared)


# EJERCICIO 7: ¿qué pasa en la tarde?

tarde = tc[tc["franja"] == "tarde"]
COL_DIA = {"lunes a viernes": "#E69F00", "fin de semana": "#0072B2"}

fig, ax = plt.subplots(figsize=(8, 5))
for d in ["lunes a viernes", "fin de semana"]:
    parte = tarde[tarde["tipo_dia"] == d]
    ax.scatter(parte["transito_miles"], parte["no2"], s=15, alpha=0.6, color=COL_DIA[d], label=d)
ax.set_title("La tarde en Tres Cruces, según el tipo de día")
ax.set_xlabel("Miles de vehículos por hora")
ax.set_ylabel("NO2 (µg/m³)")
ax.legend()
plt.savefig(GRAFICOS / "ej7_tarde_por_tipo_de_dia.png")
plt.show()

print(tarde.groupby("tipo_dia")["transito_miles"].mean())
