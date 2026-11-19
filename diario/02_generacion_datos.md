# Bloque 2: El proceso generador de datos (clase 2)

**Qué intenté.** Entender de dónde salen los datos antes de analizarlos: qué
proceso los generó y qué representa cada fila. Armamos un dataset a partir de
un diccionario y convertimos variables a categóricas y ordinales.

**Qué falló.** Confundía datos simulados con datos sintéticos. Los simulados
salen de un modelo que uno define; los sintéticos imitan datos reales, por
ejemplo remuestreando filas (bootstrap) o sacando valores de una distribución.
Tampoco tenía claro que agregar filas sintéticas no agrega información nueva.

**Qué decidí.** Antes de usar una base, preguntarme quién la generó, cómo y qué
es una fila. Y tratar los datos sintéticos como una herramienta para practicar
o probar código, no como evidencia. Esto volvió a aparecer en el proyecto con
la aumentación de datos.
