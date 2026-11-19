# Leer un CSV declarando los faltantes

Cuando una base marca los datos faltantes con un código (por ejemplo `-99`),
hay que declararlo al leer. Si no, se trata como un número real (ver
`errores/faltantes_disfrazados.md`).

## Python

```python
import io
import pandas as pd

texto = "id,edad,ciudad\n1,20,Montevideo\n2,-99,\n3,22,Salto\n"
df = pd.read_csv(io.StringIO(texto), na_values=[-99])

print(df.isna().sum())   # faltantes por columna: edad 1, ciudad 1
print(df["edad"].describe())
```

Con un archivo real, en lugar de `io.StringIO(texto)` va la ruta:
`pd.read_csv("datos/archivo.csv", na_values=[-99])`.

## R

```r
library(readr)

texto <- "id,edad,ciudad\n1,20,Montevideo\n2,-99,\n3,22,Salto\n"
df <- read_csv(I(texto), na = c("", "NA", "-99"))

colSums(is.na(df))   # faltantes por columna
summary(df$edad)
```

## Después de leer, siempre

1. Cuántas filas y columnas hay.
2. Qué tipo tiene cada columna.
3. Mínimo y máximo de las numéricas: un valor imposible indica un faltante
   sin declarar.
