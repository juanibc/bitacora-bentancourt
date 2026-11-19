# Clase 7: perfilado y estadística básica

Código: perfilado.py

Esta no es una consigna de la profe. En clase se hizo el perfilado con los datos de ozono, pero ese archivo no está en el repositorio del curso, así que repetí los mismos pasos con la tabla de tránsito y aire de junio de 2024.

## Perfilado

- La tabla tiene 2160 filas: 720 horas por cada una de las 3 estaciones.
- El tránsito está completo. Al NO2 le faltan 1214 valores y al PM2.5 470.
- No hay filas repetidas, y la combinación estación + hora tampoco se repite, así que sirve como identificador.

## Media, mediana y percentil 95 del PM2.5

- Curva de Maroñas: media 20.1, mediana 11.9, percentil 95 67.8
- Museo Romántico: media 10.7, mediana 6.4, percentil 95 33.5
- Tres Cruces: media 21.7, mediana 15.9, percentil 95 57.7

En las tres estaciones la media es bastante más alta que la mediana. Eso pasa porque hay algunas horas con valores muy altos que tiran la media para arriba.

## Si se cuelan errores

Agregué 10 valores falsos de 500 a los datos de Tres Cruces:

- la media pasa de 21.7 a 33.6
- la mediana pasa de 15.9 a 16.3
- el percentil 95 pasa de 57.7 a 68

Qué aprendí:

Antes de calcular cualquier cosa hay que ver qué es una fila y si el identificador se repite. Y la media se mueve mucho con unos pocos valores raros, la mediana casi nada. Por eso conviene mirar más de una medida, y revisar los valores extremos antes de confiar en un promedio.
