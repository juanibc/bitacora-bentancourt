# Unir dos tablas y verificar el resultado

Una unión puede perder correspondencias sin dar error (ver
`errores/clave_no_une.md`). Por eso, después de unir, hay que contar.

## Python

```python
import pandas as pd

encuesta = pd.DataFrame({"id": ["P01", "P02", "P03"], "edad": [20, 21, 22]})
juego = pd.DataFrame({"id": ["P01", "P03"], "seguridad": [4, 5]})

base = encuesta.merge(juego, on="id", how="left", indicator=True)
print(base["_merge"].value_counts())
# both: 2 (están en las dos tablas)
# left_only: 1 (está en la encuesta, no en el juego)
```

## R

```r
library(dplyr)

encuesta <- tibble(id = c("P01", "P02", "P03"), edad = c(20, 21, 22))
juego <- tibble(id = c("P01", "P03"), seguridad = c(4, 5))

base <- left_join(encuesta, juego, by = "id")
sum(!is.na(base$seguridad))              # 2 con las dos fuentes
sum(is.na(base$seguridad))               # 1 sin correspondencia
nrow(anti_join(juego, encuesta, by = "id"))  # 0 del juego sin encuesta
```

## Qué revisar

1. Que la cantidad de filas sea la esperada: si aumenta, hay claves
   repetidas.
2. Cuántas filas quedaron sin correspondencia, y si tiene sentido.
3. Que un NA de la unión no se interprete como un valor: significa "no está
   en la otra tabla".
