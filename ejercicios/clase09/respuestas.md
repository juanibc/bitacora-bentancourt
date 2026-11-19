# Clase 9: unir dos fuentes y gráficos por grupo

El código está en union_y_graficos.py y los gráficos quedan en la carpeta graficos.

En clase se unieron los datos de ozono y de PM2.5 de la Intendencia. Esos archivos no están en el repositorio del curso, así que hice lo mismo con el NO2 y el PM2.5 de la tabla de tránsito y aire de junio de 2024. Los separé en dos tablas, como si vinieran de dos archivos distintos, y después los volví a unir.

## La unión

La tabla de NO2 tiene 946 filas y solo dos estaciones, Curva de Maroñas y Tres Cruces. La de PM2.5 tiene 1690 filas y las tres estaciones. Uniendo por estación y hora, y quedándome solo con lo que está en las dos, quedan 946 filas, 655 de Curva de Maroñas y 291 de Tres Cruces.

Museo Romántico desaparece de la unión porque ahí no se mide el NO2. Igual no se pierde, sigue estando en la tabla de PM2.5 y se puede graficar, lo que no se puede es compararla con el NO2.

## Los gráficos

En el primero está el PM2.5 promedio de cada día, con una línea por estación. Las tres suben y bajan bastante juntas, así que hay días en que el aire está peor en toda la ciudad.

El segundo es una caja de PM2.5 por estación. Museo Romántico es la que tiene valores más bajos (mediana 6.4) y Tres Cruces la más alta (mediana 15.9).

El tercero es el NO2 contra el PM2.5 en las horas que tienen los dos. Tienen algo de relación, con una correlación de 0.52, cuando uno está alto el otro también suele estarlo.

## Qué aprendí

Antes de unir hay que ver qué grupos hay en cada tabla, porque lo que no está en las dos se pierde en la unión. Y para comparar grupos en un gráfico alcanza con usar un color o una caja por grupo, no hace falta un gráfico para cada uno.
