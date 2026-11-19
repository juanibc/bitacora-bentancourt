# Clase 4: cargar datos e identificar la variable ID
# Datos: cantidad de residuos en la Estación de Transferencia, 2023
# (Intendencia de Montevideo, catálogo de datos abiertos)

import pandas as pd

URL = "https://ckan-data.montevideo.gub.uy/dataset/f7662ff2-5962-45df-a085-0640813dc4cb/resource/3f9b098b-fb30-47c6-a367-911bb0d1bf49/download/cantidad_de_residuos_en_la_estacion_de_transferencia_2023.csv"
df = pd.read_csv(URL)

# Tamaño y tipos
print(df.shape)
df.info()

# ¿Cuál columna es el ID? Comparo valores distintos con la cantidad de filas
print(len(df))
print(df["pesada"].nunique())
print(df["matricula_letra"].nunique())

# Faltantes por columna
print(df.isna().sum())

# Columnas que están vacías enteras
vacias = df.columns[df.isna().all()]
print(len(vacias))
print(list(vacias))

# Filas repetidas
print(df.duplicated().sum())

# Las fechas vinieron como texto
print(df["fecha"].head())
df["fecha"] = pd.to_datetime(df["fecha"], format="%d/%m/%y %H:%M")
print(df["fecha"].min(), df["fecha"].max())

# Control: el peso neto tendría que ser el bruto menos la tara
print((df["peso_bruto"] - df["tara"] != df["peso_neto"]).sum())
