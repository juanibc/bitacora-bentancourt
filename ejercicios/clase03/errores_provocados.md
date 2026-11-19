# Clase 3: seis errores provocados

La consigna del anexo de errores pedía provocar seis errores, tres en Python y tres en R, de causas distintas. Para cada uno anoté la línea, el mensaje y las tres preguntas: de qué tipo es el problema, sobre qué objeto pasó, y qué esperaba el programa y qué encontró. Los mensajes de R salen en español porque lo tengo instalado así.

## Python 1: un nombre que no existe

    pesos = [45.0, 120.5, 15.0]
    print(peso)

    NameError: name 'peso' is not defined. Did you mean: 'pesos'?

Es un problema de nombre, sobre peso. Esperaba una variable peso y no existe porque la llamé pesos. Python hasta sugiere el nombre correcto. Se arregla con print(pesos).

## Python 2: el tipo no corresponde

    edad = "20"
    print(edad + 1)

    TypeError: can only concatenate str (not "int") to str

Es un problema de tipo, sobre edad. Con un texto, el + espera juntar dos textos y encontró un número. Se arregla convirtiendo antes: print(int(edad) + 1).

## Python 3: el archivo no está

    import pandas as pd
    df = pd.read_csv("caja_negra.csv")

    FileNotFoundError: [Errno 2] No such file or directory: 'caja_negra.csv'

Es un problema de archivo. Lo buscó en la carpeta desde donde se ejecuta el script, pero el archivo está en datos. Se arregla armando la ruta desde la carpeta del script, con Path(__file__).parent / "datos" / "caja_negra.csv".

## R 1: falta cerrar un paréntesis

    print(mean(c(1, 2, 3))

    Error: unexpected end of input

Es un problema del código, de sintaxis. R esperaba un paréntesis más y se terminó la línea. En la consola no da error, se queda esperando con un +. Se arregla agregando el paréntesis que falta.

## R 2: un valor que no se puede convertir

    peso <- c("45,0", "120,5")
    as.numeric(peso)

    [1] NA NA
    Aviso:
    NAs introducidos por coerción

Es un problema de valor, sobre peso. R espera números con punto y encontró coma. Lo importante es que no es un error, es un aviso: el código sigue y los pesos quedan como NA. Python en el mismo caso sí da error. Se arregla cambiando la coma por punto antes, con as.numeric(sub(",", ".", peso)).

## R 3: una columna que no existe

    df <- data.frame(peso = c(45, 120.5))
    df[, "pesos"]

    Error en `[.data.frame`(df, , "pesos"):
      columnas no definidas seleccionadas

Es un problema de columna, sobre pesos. Buscaba una columna pesos y se llama peso. Se arregla mirando los nombres con names(df).

## Qué me llevo

Primero leer la última línea del mensaje, que es donde dice el tipo de problema. Y que R calla más que Python: a veces convierte o pone NA con un aviso nada más, así que no dar error no quiere decir que haya salido bien.
