# Clase 11: leer la foto de un ticket con IA

El código está en leer_ticket.py y la foto es la del ticket de la clase, ticket.jpg.

En clase se usó Gemini, de Google. En el material también estaba la versión para Groq, que hace lo mismo con otro servicio, y es la que usé yo. El modelo que leyó el ticket es Qwen.

El script manda la foto al modelo y le pide que devuelva los ítems como una tabla CSV con la descripción y el monto. Para mandarla, la foto se pasa a texto en base64. Pesa 45390 bytes y en base64 queda en 60520 caracteres, más o menos 4/3 del tamaño original.

La clave de Groq está guardada en clave_groq.txt, que está en el .gitignore y no se sube.

## Resultado

La respuesta llegó bien, con código 200, y la tabla fue

- LECHE FRESCA DESC. C, 18.00
- PAN FRANCES GR.X UN, 32.00

La suma da 50, que es el total impreso en el ticket. Dejó afuera el total, la tarjeta, el descuento de la ley 19210 y el cambio, como se le había pedido.

El modelo devolvió la tabla entre comillas de código aunque se le pidió solo el CSV, por eso el script las saca antes de leerla con pandas.

## Qué aprendí

Que la suma dé igual al total es una buena forma de controlar, pero no alcanza, porque si se equivocara en dos ítems y los errores se compensaran la suma daría bien igual. Lo que devuelve la IA hay que revisarlo como cualquier otro dato, mirando la foto. Y la clave es como una contraseña, nunca tiene que quedar en el repositorio.
