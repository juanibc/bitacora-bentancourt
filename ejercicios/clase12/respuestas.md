# Clase 12: tránsito y calidad del aire

Código: transito_aire.py. Los datos se leen del repositorio del curso y los gráficos quedan en la carpeta graficos.

La tabla tiene una fila por estación y hora, 720 horas en cada una de las tres estaciones.

## Ejercicio 1: faltantes

El tránsito no tiene faltantes. El NO2 tiene 65 en Curva de Maroñas, 429 en Tres Cruces y 720 en Museo Romántico, o sea que en Museo Romántico no se mide. El PM2.5 tiene 144 en Museo Romántico y 326 en Tres Cruces.

De las variables nuevas, la única con faltantes es log_pm25, y tiene exactamente los mismos que pm25, porque sale de ahí. Las demás salen de la hora y del tránsito, que están completos.

## Ejercicio 2: la hora pico

La consigna marca como hora pico las 7, 8, 9, 17, 18 y 19. Pero en el gráfico de Tres Cruces de lunes a viernes, las 7, 18 y 19 tienen menos tránsito que el mediodía, y de 10 a 16 hay mucho tránsito y no están marcadas. El tránsito sube a las 8 y se queda alto hasta las 17, no tiene dos picos. Hice una variable nueva, mucho_transito, que marca de 8 a 17.

## Ejercicio 3: PM2.5 por franja

El PM2.5 es más alto de noche en las tres estaciones, por ejemplo 31.9 en Tres Cruces. El tránsito en cambio es más alto de tarde. No coinciden, así que el PM2.5 no depende solo de los autos de esa hora.

## Ejercicio 4: agregar la franja al modelo

El R² pasa de 0.473 a 0.486. Mejora muy poco, y agregar variables casi siempre sube un poco el R² igual.

## Ejercicio 5: la noche

De las franjas, solo la noche se distingue de cero (p-valor 0.012). Con una variable noche que vale 1 o 0, el coeficiente da 3.82: a igual tránsito y PM2.5, de noche el NO2 es 3.82 más alto. El R² da 0.481, casi lo mismo que con todas las franjas pero con una sola variable.

## Ejercicio 6: interacciones

La recta más empinada es la de la madrugada, con pendiente 2.94. Las otras van de 0.51 a 1.09.

En el modelo con interacción, fuera de la madrugada cada mil autos suman 0.58 de NO2, y en la madrugada se le suman 2.36 más, o sea 2.94. El R² da 0.398, más bajo que antes porque este modelo no tiene el PM2.5.

## Ejercicio 7: la tarde

Los dos grupos son los días de semana y el fin de semana. De lunes a viernes a la tarde pasan unos 42 mil autos por hora y el fin de semana unos 29 mil.

## Qué aprendí

Hay que mirar los datos antes de definir una variable, la hora pico de la consigna no coincidía con lo que mostraba el gráfico. Una variable calculada hereda los faltantes de la original. Que el R² suba un poco no quiere decir que el modelo sea mejor. Y si en un gráfico aparecen grupos separados, hay otra variable escondida, acá el tipo de día.
