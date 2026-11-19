# El proceso generador de datos (clase 2)

Qué intenté: Entender de dónde salen los datos antes de analizarlos, qué
proceso los generó y qué representa cada fila de las tablas generadas o descargadas. 
Armamos un dataset a partir de un diccionario y convertimos variables a categóricas y ordinales.

Qué falló: Confundía datos simulados con datos sintéticos. Los simulados
salen de un modelo que uno define, mientras que los sintéticos imitan datos reales, por
ejemplo remuestreando filas con bootstrap, o sacando valores de una distribución.

Qué decidí: Antes de usar una base, concentrarme en ver quién la generó, cómo y qué
es cada fila. También tratar los datos sintéticos como una herramienta para practicar
o probar código, no como evidencia. Esto volvió a aparecer en el proyecto con
la aumentación de datos.
