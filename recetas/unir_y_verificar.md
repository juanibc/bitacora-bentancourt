# Unir dos tablas y revisar el resultado

Una unión puede dejar registros sin pareja sin dar ningún error (ver el error de la clave que no une). Por eso después de unir hay que contar.

En Python:

    import pandas as pd

    encuesta = pd.DataFrame({"id": ["P01", "P02", "P03"], "edad": [20, 21, 22]})
    juego = pd.DataFrame({"id": ["P01", "P03"], "seguridad": [4, 5]})

    base = encuesta.merge(juego, on="id", how="left", indicator=True)
    print(base["_merge"].value_counts())

indicator=True agrega una columna que dice si cada fila estaba en las dos tablas (both) o solo en la de la izquierda (left_only). Acá da 2 y 1.

En R:

    library(dplyr)

    encuesta <- tibble(id = c("P01", "P02", "P03"), edad = c(20, 21, 22))
    juego <- tibble(id = c("P01", "P03"), seguridad = c(4, 5))

    base <- left_join(encuesta, juego, by = "id")
    sum(!is.na(base$seguridad))                  # 2 con las dos tablas
    sum(is.na(base$seguridad))                   # 1 sin pareja
    nrow(anti_join(juego, encuesta, by = "id"))  # 0 del juego sin encuesta

Qué revisar:

1. Que salgan las filas que esperaba. Si son más, la clave se repite en la otra tabla.
2. Cuántas filas quedaron sin pareja y si tiene sentido.
3. Que un vacío que viene de la unión quiere decir "no está en la otra tabla", no es un valor.
