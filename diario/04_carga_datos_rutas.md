# Bloque 4: Carga de datos y rutas (clases 3 y 4)

**Qué intenté.** Leer datos de distintos formatos (CSV y Excel) y entender que
un archivo no es una tabla: al leerlo hay que decidir el separador, el
encabezado, la codificación y los tipos.

**Qué falló.** En un Excel la tabla no siempre empieza en la primera fila, y
puede haber varias hojas: hay que indicar cuál leer. También me costaron los
valores faltantes "disfrazados", como un `-99` que si no se declara entra en
las cuentas como un número. Y las rutas absolutas del tipo `C:/Users/...`,
que solo funcionan en mi computadora.

**Qué decidí.** Después de leer, inspeccionar siempre: cuántas filas, qué
tipos y qué valores raros hay. Declarar los faltantes al leer
(`na_values` en Python, `na` en R). Y usar rutas relativas al proyecto, con
`Path` en Python o `here()` en R, para que el código funcione en cualquier
computadora.
