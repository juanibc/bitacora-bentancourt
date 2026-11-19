# Clase 2: datos sintéticos a partir de la caja negra

import numpy as np
import pandas as pd

# Datos de la caja negra
datos_caja = {
    "objeto_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "textura": ["suave", "rugoso", "poroso", "suave", "rugoso",
                "suave", "poroso", "rugoso", "suave", "poroso"],
    "rigidez": ["blando", "rígido", "medio", "blando", "rígido",
                "rígido", "blando", "medio", "medio", "blando"],
    "num_aristas": [0, 8, 0, 4, 12, 0, 0, 6, 4, 0],
    "peso_estimado_g": [45.0, 120.5, 15.0, 85.0, 210.0,
                        35.0, 18.5, 95.0, 70.0, 22.0],
    "certeza_observador": [5, 4, 3, 5, 4, 2, 4, 3, 4, 3],
}
df = pd.DataFrame(datos_caja)
print(df["peso_estimado_g"].mean())

# Bootstrap: 100 filas sacadas al azar de las 10, con reposición
df_bootstrap = df.sample(n=100, replace=True, random_state=42)
print(df_bootstrap["peso_estimado_g"].mean())

# Cuántos objetos distintos hay en las 100 filas
print(df_bootstrap["objeto_id"].nunique())

# Normal: 500 pesos inventados con la media y el desvío de los 10
media = df["peso_estimado_g"].mean()
desvio = df["peso_estimado_g"].std()
np.random.seed(42)
pesos_normal = np.random.normal(media, desvio, 500)
print(pesos_normal.mean())

# Cuántos pesos quedaron en 0 o negativos
print((pesos_normal <= 0).sum())

# Recortar: ningún peso por debajo de 1 g
pesos_recortados = np.clip(pesos_normal, 1, None)
print(pesos_recortados.mean())
print((pesos_recortados == 1).sum())
