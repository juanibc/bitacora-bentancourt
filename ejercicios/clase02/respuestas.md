# Clase 2: datos sintéticos

Código: datos_sinteticos.py

Con los 10 objetos de la caja negra generé datos nuevos de dos formas: con bootstrap (100 filas sacadas al azar de las 10, con reposición) y con una normal (500 pesos inventados con la media y el desvío de los 10).

Resultados:

- Peso medio de los 10 originales: 71.6 g
- Peso medio del bootstrap: 74.4 g. Las 100 filas salen de los mismos 10 objetos, no aparece ningún peso nuevo.
- Peso medio de la normal: 72 g. Pero 57 de los 500 pesos dieron 0 o negativos, que no puede ser.
- Al recortar esos pesos a 1 g, la media sube a 74.9 g y quedan 58 pesos exactamente en 1 g.

Qué aprendí:

Tener 100 filas no es tener 100 objetos, el bootstrap repite lo que ya había. La normal sí inventa valores nuevos, pero como los 10 objetos son muy distintos entre sí, inventa pesos imposibles. Y corregirlos también cambia los datos. Es lo mismo que pasó con la aumentación de datos en el proyecto, más filas no es más información.
