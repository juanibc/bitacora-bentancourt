# Clase 3: crear un dataset y volver a cargarlo (ejercicios 1 a 8)
# Antes, correr una vez generar_archivos.py para crear la carpeta datos/

from pathlib import Path

import pandas as pd

# Carpeta de este archivo, para que las rutas funcionen desde cualquier lado
DATOS = Path(__file__).parent / "datos"


# EJERCICIO 1: declarar los tipos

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

df["textura"] = df["textura"].astype("category")
df["rigidez"] = pd.Categorical(df["rigidez"], categories=["blando", "medio", "rígido"], ordered=True)
df["certeza_observador"] = pd.Categorical(df["certeza_observador"], categories=[1, 2, 3, 4, 5], ordered=True)
print(df.dtypes)


# EJERCICIO 2: las reglas de los datos como código

df_roto = df.copy()
df_roto.loc[0, "peso_estimado_g"] = -12.0
df_roto.loc[3, "num_aristas"] = -1
df_roto.loc[7, "objeto_id"] = 1


def validar(datos):
    """Devuelve la lista de problemas. Lista vacía = datos válidos."""
    problemas = []
    if (datos["peso_estimado_g"] <= 0).any():
        problemas.append("peso menor o igual a 0")
    certeza = datos["certeza_observador"].astype(int)
    if ((certeza < 1) | (certeza > 5)).any():
        problemas.append("certeza fuera de 1 a 5")
    if (datos["num_aristas"] < 0).any():
        problemas.append("aristas negativas")
    if datos["objeto_id"].duplicated().any():
        problemas.append("objeto_id repetido")
    return problemas


print(validar(df))
print(validar(df_roto))


# EJERCICIO 3: el diccionario de variables

diccionario = pd.DataFrame({
    "variable": ["objeto_id", "textura", "rigidez", "num_aristas",
                 "peso_estimado_g", "certeza_observador"],
    "tipo": ["identificador", "categórica", "categórica ordenada", "numérica entera",
             "numérica", "categórica ordenada"],
    "unidad": ["", "", "", "aristas", "gramos", ""],
    "instrumento": ["número asignado", "tacto", "tacto", "conteo táctil",
                    "estimación táctil, 15 s, sin ver el objeto", "lo dice el observador"],
    "rango_valido": ["sin repetidos", "suave, rugoso, poroso", "blando, medio, rígido",
                     "0 o más (0 = no tiene aristas)", "mayor a 0", "1 a 5"],
    "faltante": ["no puede faltar", "vacío", "vacío", "vacío si no se pudo contar",
                 "vacío", "vacío"],
})
diccionario.to_csv(DATOS / "diccionario_variables.csv", index=False)
print(diccionario)


# EJERCICIO 4: qué se pierde al guardar en CSV

# Guardado sin index=False
df.to_csv(DATOS / "caja_negra_mio.csv")
df_leido = pd.read_csv(DATOS / "caja_negra_mio.csv")
print(df_leido.columns)
print(df_leido["rigidez"].dtype)

# Corregido
df.to_csv(DATOS / "caja_negra_mio.csv", index=False)
df_leido = pd.read_csv(DATOS / "caja_negra_mio.csv")
df_leido["rigidez"] = pd.Categorical(df_leido["rigidez"], categories=["blando", "medio", "rígido"], ordered=True)
print(df_leido.columns)
print(df_leido["rigidez"].dtype)

# Con parquet (necesita pip install pyarrow)
# df.to_parquet(DATOS / "caja_negra_mio.parquet")
# df_parquet = pd.read_parquet(DATOS / "caja_negra_mio.parquet")
# print(df_parquet["rigidez"].dtype)


# EJERCICIO 5: el CSV que armó Excel

# Sin argumentos da error:
# pd.read_csv(DATOS / "caja_negra_excel.csv")
# UnicodeDecodeError: 'utf-8' codec can't decode byte 0xed in position 109

bueno = pd.read_csv(DATOS / "caja_negra_excel.csv", sep=";", decimal=",", encoding="latin-1")
print(bueno["peso_estimado_g"].dtype)

# Sin decimal="," no da error, pero el peso queda como texto
sin_decimal = pd.read_csv(DATOS / "caja_negra_excel.csv", sep=";", encoding="latin-1")
print(sin_decimal["peso_estimado_g"].dtype)
print(sin_decimal["peso_estimado_g"].head())


# EJERCICIO 6: dónde está el archivo

print(Path.cwd())

ruta = DATOS / "caja_negra.csv"
if ruta.exists():
    df_base = pd.read_csv(ruta)
    print(df_base.shape)
else:
    print("No está el archivo, correr antes generar_archivos.py")


# EJERCICIO 7: el -99 que se lleva puesta la media

ingenuo = pd.read_csv(DATOS / "caja_negra_faltantes.csv")
print(ingenuo["peso_estimado_g"].mean())

for columna in ingenuo.columns:
    print(columna, ingenuo[columna].unique())

declarado = pd.read_csv(DATOS / "caja_negra_faltantes.csv", na_values=[-99, "s/d"])
print(declarado["peso_estimado_g"].mean())
print(declarado.isna().sum())


# EJERCICIO 8: el archivo del equipo vecino

vecino = pd.read_csv(DATOS / "equipo_vecino.csv")
print(vecino.dtypes)
print(vecino.head())

# El punto es separador de miles: 1.295 es mil doscientos noventa y cinco
vecino = pd.read_csv(DATOS / "equipo_vecino.csv", thousands=".")
print(vecino.head())

# Nombres de columna en minúscula y sin espacios
vecino.columns = vecino.columns.str.strip().str.lower().str.replace(" ", "_")

# Fecha
vecino["fecha_operacion"] = pd.to_datetime(vecino["fecha_operacion"], format="%d/%m/%Y")

# Sucursal sin espacios de más
print(vecino["sucursal"].unique())
vecino["sucursal"] = vecino["sucursal"].str.strip().astype("category")
print(vecino["sucursal"].unique())

print(vecino.dtypes)
print(vecino.describe())
