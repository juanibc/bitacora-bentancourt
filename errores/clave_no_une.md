# Una clave escrita distinto no une, y no da error

Al unir dos tablas por una clave de texto, como un nombre, un código o un correo, un registro que está en las dos tablas puede quedar sin pareja. La unión no da ningún error, simplemente deja vacías las columnas de la otra tabla.

Pasa porque para la computadora "Ana@correo.com" y "ana@correo.com" son textos distintos. Lo mismo con un espacio al final.

    import pandas as pd

    a = pd.DataFrame({"clave": ["Ana@correo.com", "beto@correo.com"], "edad": [20, 21]})
    b = pd.DataFrame({"clave": ["ana@correo.com", "beto@correo.com "], "nota": [8, 9]})

    print(a.merge(b, on="clave", how="left"))  # la nota queda vacía en las dos filas

Lo detecté contando, después de unir, cuántas filas tenían datos de las dos tablas, y comparándolo con lo que esperaba.

Qué aprendí: antes de unir, pasar la clave a minúsculas y sacarle los espacios (es lo que hace la función normalizar_clave). Y después de unir, contar siempre cuántas filas quedaron con y sin pareja (está en la receta unir_y_verificar).
