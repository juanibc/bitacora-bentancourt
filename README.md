# bitacora-bentancourt

Bitácora personal del curso Introducción a la Ciencia de Datos (UM, 2026).
Registro lo que fui aprendiendo en cada bloque del curso, los errores que
cometí y los procedimientos que me sirvieron.

## Qué hay en cada carpeta

- diario: una entrada por bloque del curso, con tres campos: qué intenté, qué falló y qué decidí.
- errores: errores que cometí, cómo los detecté y cómo se manifiestan.
- recetas: procedimientos resueltos que puedo volver a usar.
- funciones: funciones propias, documentadas y con un caso de prueba.
- ejercicios: ejercicios de clase resueltos en Python, una carpeta por clase.

## Ejercicios

- Clase 2: datos sintéticos, bootstrap y normal.
- Clase 3: las 12 preguntas de fundamentos, los ejercicios 1 a 8 de crear y cargar un dataset, y seis errores provocados (3 en Python y 3 en R).
- Clase 4: cargar los datos de residuos e identificar la variable ID.
- Clase 5: del seudocódigo al código.
- Clase 6: de la tabla al cuestionario, y seis preguntas de encuesta corregidas.
- Clase 7: perfilado y estadística básica.
- Clase 8: corregir un gráfico.
- Clase 9: unir dos fuentes y gráficos por grupo.
- Clase 10: correlación entre el tránsito y la calidad del aire.
- Clase 11: leer la foto de un ticket con IA.
- Clase 12: tránsito y calidad del aire, ejercicios 1 a 7.
- Clase 14: unir tablas, ejercicios 58 a 61.

Las clases 7, 8, 9 y 10 no tenían una consigna escrita. Son prácticas que armé siguiendo los ejemplos de esas clases.

Para correr el código hace falta Python con pandas, numpy, matplotlib, statsmodels y requests (pip install pandas numpy matplotlib statsmodels requests). Los ejercicios de la clase 3 usan datos que se crean corriendo antes generar_archivos.py. Las clases 4, 7, 9, 10 y 12 leen los datos de internet. La clase 11 necesita una clave propia de Groq guardada en clave_groq.txt, que no se sube.

## Fuentes

Las consignas, los datos de práctica, el generador de datos de la clase 3 y la foto del ticket son del repositorio del curso: https://github.com/DavytJ/Introduccion-a-la-ciencia-de-datos

Los datos de residuos de la clase 4 son del catálogo de datos abiertos de la Intendencia de Montevideo: https://catalogodatos.gub.uy

## Uso de IA

Usé un asistente de IA para asistencia de escritura de código de los ejercicios, ordenar la estructura de la bitácora y armar una estructura de los archivos .md.
