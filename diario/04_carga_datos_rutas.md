# Carga de datos y rutas (clases 3 y 4)

Qué intenté: Leer datos de distintos formatos (CSV y Excel) y entender las distintas configuraciones 
a tener en cuenta, que al leerlo hay que decidir el separador, el
encabezado, la codificación y los tipos.

Qué falló: En un Excel la tabla no siempre empieza en la primera fila, y
puede haber varias hojas, hay que indicar cuál leer. También era nuevo para mi los
valores faltantes "disfrazados", como un "-99", que si no se declara entra en
las cuentas como un número. Las rutas absolutas del tipo "C:/Users/..." ya sabía de no usarlo, 
pero no tenía del todo claro cómo aplicar rutas dinámicas en Github.

Qué decidí: Después de importar archivos, hacer una primera inspección siempre, cuántas filas, qué
tipos y qué valores raros hay. Declarar los faltantes al leer, y usar rutas relativas al proyecto, con
"Path" en Python o "here()" en R, para que el código funcione en cualquier computadora.
