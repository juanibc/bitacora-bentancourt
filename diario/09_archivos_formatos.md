# Archivos, formatos y rutas (clase 14)

Qué intenté: Entender qué es un archivo por dentro, una secuencia de bytes
con un nombre. En un archivo de texto plano, como un CSV, cada byte (o grupo
de bytes) es un carácter. En uno binario, como un ".rds" de R o una imagen,
los bytes no son caracteres.

Qué falló: Creía que la extensión definía el contenido, pero es solo
parte del nombre, cambiarle ".csv" por ".txt" no cambia nada adentro. También
me costó la codificación: en UTF-8 la "ó" ocupa dos bytes (C3 B3), y si se lee
como latin-1 aparece "UniÃ³n" en lugar de "Unión". Y un mismo script buscaba
los archivos en carpetas distintas según cómo lo corría en VS Code.

Qué decidí: Leer primero con UTF-8. Recientemente python ya hace esto por defecto.
Y empezar cada script fijando la carpeta de trabajo, para que las rutas relativas no dependan de cómo lo
ejecuto ("Path.cwd()" en Python o "getwd()" en R muestran dónde se está trabajando).
