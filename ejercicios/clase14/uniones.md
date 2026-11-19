# Clase 14: ejercicios 58 a 61, unir tablas

Los ejercicios eran en papel. Los del 58 al 60 los comprobé en pandas con comprobar_uniones.py.

En una unión izquierda se quedan todas las filas de la tabla de la izquierda, y si una no encuentra pareja las columnas nuevas quedan vacías. En una interna se quedan solo las filas que tienen pareja en las dos tablas.

## Ejercicio 58

a) Unión izquierda de vuelos con aerolineas por carrier:

- vuelo 1, UA, United Air Lines Inc.
- vuelo 2, AA, American Airlines Inc.
- vuelo 3, B6, JetBlue Airways
- vuelo 4, UA, United Air Lines Inc.
- vuelo 5, DL, vacío

b) La interna tendría 4 filas.

c) Se pierde el vuelo 5, porque DL no está en la tabla de aerolíneas.

## Ejercicio 59

a) En vuelos la clave es dest y en aeropuertos es faa.

b) Unión izquierda:

- vuelo 1, IAH, George Bush Intercontinental
- vuelo 2, MIA, Miami Intl
- vuelo 3, SJU, vacío
- vuelo 4, ORD, Chicago Ohare Intl
- vuelo 5, ATL, Hartsfield Jackson Atlanta Intl

c) La interna tendría 4 filas, se pierde el vuelo 3 porque SJU no está en aeropuertos.

Si se unen las dos tablas quedan dos columnas name, una con el nombre de la aerolínea y otra con el del aeropuerto. Les pondría name_aerolinea y name_aeropuerto.

## Ejercicio 60

a) Con clave origin y hour quedan 3 filas, una por vuelo.

b) Con clave origin solamente quedan 6 filas, porque cada vuelo encuentra las dos horas de clima de su aeropuerto.

c) Resultado de b (vuelo, origin, hora del vuelo, hora del clima, visibilidad):

- 1, EWR, 5, 5, 10
- 1, EWR, 5, 6, 2
- 2, EWR, 6, 5, 10
- 2, EWR, 6, 6, 2
- 3, JFK, 5, 5, 10
- 3, JFK, 5, 6, 0.5

d) Sirve la de origin y hour. La otra le pone a cada vuelo el clima de horas en las que no salió, por ejemplo el vuelo 1 aparece con visibilidad 10 y con 2.

Si en clima no estuviera la fila de JFK a las 5, la izquierda seguiría con 3 filas, la interna tendría 2, y el vuelo 3 quedaría con la visibilidad vacía.

## Ejercicio 61

Vuelos tiene 27.004 filas.

a) A da igual, B da menos, C da más y D da igual.

b) En B se perdieron 680 vuelos (27.004 - 26.324), los que van a un destino que no está en la tabla de aeropuertos.

c) 646.428 / 27.004 da 23.94, cada vuelo aparece unas 24 veces, una por cada hora del día. A la clave le falta la hora.

d) Si la unión es izquierda no cambia, siguen las 27.004 filas y los 4.479 vuelos sin avión quedan vacíos. Si es interna se pierden y quedan 22.525.

Para estudiar la antigüedad de los aviones haría primero la izquierda, para ver cuántos vuelos no tienen datos del avión y si tienen algo en común, por ejemplo la misma aerolínea. Después calcularía la antigüedad con los que sí tienen datos.

## Qué aprendí

Antes de unir hay que saber cuántas filas espero. Si salen más, la clave no alcanza para identificar una sola fila de la otra tabla. Y una clave incompleta no da error, multiplica las filas sin avisar.
