# Clase 8: las partes de un gráfico
# Los valores son las medias mensuales de ozono del ejemplo de clase
# (enero a abril de 2024).

from pathlib import Path

import matplotlib.pyplot as plt

GRAFICOS = Path(__file__).parent / "graficos"
GRAFICOS.mkdir(exist_ok=True)

meses = [1, 2, 3, 4]
ozono = [29.1, 35.5, 24.0, 25.7]

# Gráfico de partida, como estaba en clase
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(meses, ozono, color="blue")
ax.scatter(meses, ozono, color="red")
ax.set_title("Concentración de Ozono en el ambiente, por mes, 2024")
ax.set_xlabel("Fecha")
ax.set_ylabel("Valores")
plt.savefig(GRAFICOS / "partida.png")
plt.show()

# Gráfico corregido
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(meses, ozono, color="blue")
ax.scatter(meses, ozono, color="blue")
ax.set_xticks(meses, ["Enero", "Febrero", "Marzo", "Abril"])
ax.set_ylim(0, 40)
ax.set_title("Ozono: media mensual, enero a abril de 2024")
ax.set_xlabel("Mes")
ax.set_ylabel("Ozono (µg/m³)")
fig.text(0.99, 0.01, "Fuente: ejemplo de la clase 8", ha="right", fontsize=8)
plt.savefig(GRAFICOS / "corregido.png")
plt.show()
