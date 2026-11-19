# Clase 3: crear un dataset y volver a cargarlo

Código: ejercicios.py. Antes hay que correr generar_archivos.py, que es el generador de datos de la clase: crea la carpeta datos con cuatro CSV, tres de ellos mal armados a propósito.

## Ejercicio 1

Declaré textura como categórica, y rigidez y certeza como categóricas ordenadas.

El 0 en num_aristas de un objeto esférico es más un "no aplica" que una medición, porque la esfera no tiene aristas. Y si el observador no las pudo contar, tampoco es 0, es un dato faltante. Si todo se anota como 0 después no se distinguen los casos.

## Ejercicio 2

La función validar revisa cuatro reglas: peso mayor a 0, certeza entre 1 y 5, aristas no negativas y objeto_id sin repetir. Con los datos buenos no encuentra nada, y con df_roto encuentra los tres errores que se pusieron a propósito.

## Ejercicio 3

Armé el diccionario de variables con el tipo, la unidad, cómo se midió, el rango válido y cómo se marca un faltante. La columna de faltantes es la que hubiera evitado el problema del 0, porque ahí queda escrito qué significa el 0 y qué hacer si no se pudo contar.

## Ejercicio 4

Al guardar sin index=False y volver a leer pasan dos cosas: aparece una columna nueva, Unnamed: 0, que es el índice, y rigidez vuelve como texto, sin el orden. El CSV guarda los valores pero no los tipos, así que hay que volver a declararlos al leer. Parquet sí guarda los tipos, pero necesita instalar pyarrow y no lo probé.

## Ejercicio 5

Sin argumentos da este error:

    UnicodeDecodeError: 'utf-8' codec can't decode byte 0xed in position 109

El archivo usa punto y coma para separar columnas, coma para los decimales y está en latin-1 (el 0xed es la í de rígido). Se lee bien con sep=";", decimal="," y encoding="latin-1".

Si se olvida decimal="," no da error, sigue de largo pero el peso queda como texto ("45,0"). Eso es peor que un error porque no te enterás.

## Ejercicio 6

Path.cwd() muestra desde dónde se ejecuta el script, que no siempre es la carpeta del script. Por eso armé las rutas con Path(__file__).parent. Lo probé corriéndolo desde otra carpeta y funcionó.

Una ruta como C:/Users/jodavyt/... no sirve en equipo porque esa carpeta solo existe en la computadora de quien escribió el código.

## Ejercicio 7

La media del peso da 48.45 leyendo sin aclarar nada, y 85.31 declarando los faltantes.

El archivo marca los faltantes de cuatro formas: -99, s/d, NA y celda vacía. pandas reconoce solo NA y la celda vacía, -99 y s/d hay que declararlos con na_values.

Es un problema de medición más que de programación: el código corre bien en los dos casos, lo que cambia es cómo se interpreta lo que se anotó.

## Ejercicio 8

El archivo dice 1.295 (mil doscientos noventa y cinco) pero pandas lo lee como 1.295, o sea casi 1. Y 980 lo lee como 980. Quedan montos mezclados sin ningún error. Se arregla con thousands=".".

También arreglé los nombres de las columnas, la fecha que venía como texto, y la sucursal: "Centro" y "Centro " contaban como dos sucursales distintas por un espacio.

Tres cosas que se pueden decir de cómo se armó el archivo:

1. Son 40 transacciones, una por día, del 2/3 al 10/4 de 2026.
2. Los montos tienen punto de miles, así que seguramente vienen de una planilla en español.
3. La sucursal se escribía a mano, si no no habría espacios de más.

Y una pregunta para el equipo que lo armó: ¿hubo una sola transacción por día o el archivo es un resumen?
