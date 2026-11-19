# Clase 4: cargar datos e identificar el ID

El código está en carga_residuos.py. Usé los mismos datos de la clase, la cantidad de residuos que entraron a la Estación de Transferencia en 2023, que están en el catálogo de datos abiertos de la Intendencia. El script los lee directo de ahí.

## Cómo es la tabla

Tiene 1222 filas y 41 columnas. Cada fila es una pesada, o sea un camión que entra a la estación y se pesa con la carga y sin la carga. Los datos van del 30/11/2023 al 31/12/2023.

## Cuál es el ID

En clase se probaba con matricula_letra, pero esa columna tiene solo 12 valores distintos en 1222 filas, así que se repite muchísimo y no sirve como ID.

La que sirve es pesada, que tiene 1222 valores distintos, uno por fila. Tiene sentido porque la matrícula es del camión, y un mismo camión hace muchos viajes. Lo que se registra en cada fila es la pesada, no el camión.

## Otras cosas que encontré

No hay filas repetidas. Hay 10 columnas que están vacías enteras, como trayecto, municipio o lugar_salida, que están en el archivo pero no tienen ningún dato. Las columnas del permiso tienen 828 faltantes y viaje_fecha tiene 437. Las fechas vienen como texto, con el año corto (30/11/23 08:28), así que hay que convertirlas. Y el peso neto da siempre el bruto menos la tara, no hay ninguna fila donde no cierre.

## Qué aprendí

Para encontrar el ID hay que comparar cuántos valores distintos tiene cada columna con la cantidad de filas. Pero antes hay que tener claro qué es una fila, porque si pensaba que cada fila era un camión iba a elegir mal. También me quedó que una columna puede estar en el archivo y no tener nada, así que conviene mirar los faltantes antes de usar cualquier columna.
