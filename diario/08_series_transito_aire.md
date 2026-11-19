# Tránsito y calidad del aire (clases 10 a 13)

Qué intenté: Trabajar con datos de tránsito, NO2 y PM2.5 medidos por hora en
tres estaciones de Montevideo, en junio de 2024. Crear variables nuevas (hora
pico, franja horaria, tipo de día) y armar modelos para explicar el NO2.

Qué falló: La hora pico de la consigna (7 a 9 y 17 a 19) no coincidía con
los datos, el tránsito sube a las 8 y se mantiene alto hasta las 17. También
vi que una variable calculada hereda los faltantes de la original, como el
logaritmo del PM2.5, y que en una estación no se medía el NO2. En un gráfico
la tarde formaba dos grupos que no entendía, eran días de semana y fin de
semana.

Qué decidí: Mirar los datos antes de definir una variable. Revisar los
faltantes de cada estación antes de comparar. Y no confiar en que el R² suba
un poco al agregar una variable, ya que casi siempre sube.
