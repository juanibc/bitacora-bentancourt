# Bloque 7: Transformar, unir y visualizar (clases 7, 8 y 9)

**Qué intenté.** Perfilar una base (identificador, nulos y duplicados),
transformar tipos, crear variables nuevas, unir tablas y hacer gráficos por
grupo. En la clase 8 vimos la pauta del proyecto con sus 7 pasos.

**Qué falló.** Confundía una fila duplicada con una clave repetida: en el
proyecto no había filas idénticas, pero 3 personas habían respondido dos
veces. También vi que un `left_join` puede "perder" correspondencias sin dar
error si la clave está escrita distinto en las dos tablas.

**Qué decidí.** Después de cada unión, contar cuántas filas quedan con y sin
correspondencia. Antes de unir, normalizar la clave (minúsculas y sin
espacios). Y cuando hay repetidos, definir una regla (por ejemplo, quedarse
con la primera respuesta) y revisar si el resultado cambia con otra regla.
