# Leer un CSV avisando cuáles son los faltantes

Cuando una base marca los faltantes con un código, por ejemplo -99, hay que avisarlo al leer. Si no, se toma como un número real (ver el error del -99).

En Python:

    import io
    import pandas as pd

    texto = "id,edad,ciudad\n1,20,Montevideo\n2,-99,\n3,22,Salto\n"
    df = pd.read_csv(io.StringIO(texto), na_values=[-99])

    print(df.isna().sum())
    print(df["edad"].describe())

Con un archivo de verdad, en lugar de io.StringIO(texto) va la ruta, por ejemplo pd.read_csv("datos/archivo.csv", na_values=[-99]).

En R:

    library(readr)

    texto <- "id,edad,ciudad\n1,20,Montevideo\n2,-99,\n3,22,Salto\n"
    df <- read_csv(I(texto), na = c("", "NA", "-99"))

    colSums(is.na(df))
    summary(df$edad)

Después de leer, siempre mirar cuántas filas y columnas hay, qué tipo tiene cada columna y el mínimo y el máximo de las numéricas. Un valor imposible es casi siempre un faltante que no se avisó.
