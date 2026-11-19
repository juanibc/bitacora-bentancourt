# Bloque 8: Series de tiempo, tránsito y aire (clases 9 a 13)

**Qué intenté.** Trabajar con datos abiertos de la Intendencia de Montevideo:
ozono y PM2.5 medidos cada 10 minutos, unidos con datos de tránsito. Una serie
de tiempo es una columna cuyo índice es el tiempo, con un paso fijo.

**Qué falló.** Si faltan mediciones, la serie tiene huecos que no se ven: las
filas simplemente no están. Hay que completar la grilla temporal (`resample`)
para que esos huecos aparezcan como faltantes. Además, el nombre de la
estación venía con los acentos rotos por la codificación del archivo, y había
que limpiarlo antes de filtrar.

**Qué decidí.** Antes de analizar una serie, revisar el paso entre mediciones
y completar la grilla. Entendí la autocorrelación con `shift`: es correr la
serie un paso hacia atrás y correlacionarla consigo misma. Si la correlación
es alta, el valor de ahora se parece al de un rato antes.
