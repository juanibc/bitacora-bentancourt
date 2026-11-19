# Clase 6: diseño de encuestas

## De la tabla al cuestionario

La consigna era escribir el cuestionario de una encuesta a los clientes de la cafetería de la facultad, que tenía que dar una tabla con las columnas id, frecuencia, cuatro de productos, atención, tres de medios de pago, estudiante, edad y mejora.

Así me quedó el cuestionario.

1. En los últimos 30 días, ¿cuántas veces compró en la cafetería de la facultad?
   Nunca / 1 a 3 veces / 4 a 8 veces / Más de 8 veces
   Si respondió Nunca, pasa a la pregunta 5.

2. En los últimos 30 días, ¿qué productos compró? Puede marcar más de uno.
   Café / Comida / Bebidas frías / Otros

3. ¿Cómo calificaría la atención que recibió?
   1 Muy mala / 2 / 3 / 4 / 5 Muy buena

4. En los últimos 30 días, ¿con qué medios pagó? Puede marcar más de uno.
   Efectivo / Tarjeta / Transferencia

5. ¿Es estudiante de esta facultad?
   Sí / No

6. ¿Qué mejoraría del servicio de la cafetería?
   Respuesta libre

7. ¿Cuántos años tiene?

Son 7 preguntas para 13 columnas. El id no se pregunta, se asigna. La pregunta 2 da 4 columnas, una de 0 y 1 por cada producto, y la 4 da 3, una por cada medio de pago.

Tuve en cuenta varias cosas. Las preguntas de frecuencia, productos y pago dicen el período, los últimos 30 días. Después de la frecuencia hay un filtro, porque el que nunca compró no tiene que contestar productos, atención ni pago, y por eso esas columnas quedan vacías si la frecuencia es Nunca. Productos y medios de pago se pueden marcar varios, porque alguien puede pagar con tarjeta y también en efectivo, y si fuera una sola opción con "ambos" después no se podría separar en columnas. En la atención los dos extremos tienen nombre y va de malo a bueno. Y la edad va al final porque es lo más personal.

## Las seis preguntas con problemas

1. ¿Está conforme con lo que gasta en comida y en transporte?

   Pregunta dos cosas a la vez, y alguien puede estar conforme con una y no con la otra. La separaría en dos, ¿qué tan conforme está con lo que gasta en comida? y ¿qué tan conforme está con lo que gasta en transporte?, cada una de 1 (nada conforme) a 5 (muy conforme). Quedan dos variables ordinales, o sea 2 columnas.

2. ¿No le parece que gasta demasiado en salidas?

   Empuja a contestar que sí, y además está en negativo. Mejor preguntar en los últimos 30 días, ¿cuánto gastó en salidas? Da una variable cuantitativa en pesos, o si se pregunta por tramos una ordinal, 1 columna.

3. ¿Cuánto gastó últimamente en ropa?

   "Últimamente" no dice qué período y cada uno lo entiende distinto. Mejor en los últimos 30 días, ¿cuánto gastó en ropa? Es cuantitativa, 1 columna.

4. Gasto en transporte: $0 a $1.000 / $1.000 a $3.000 / $3.000 a $6.000

   Los tramos se pisan, porque alguien que gastó 1.000 entra en dos, y no hay opción para más de 6.000. Quedaría Nada / Hasta $1.000 / De $1.001 a $3.000 / De $3.001 a $6.000 / Más de $6.000. Es ordinal, 1 columna.

5. ¿Cómo paga sus gastos? Efectivo / Tarjeta / Ambos / Transferencia

   "Ambos" no dice cuáles dos, y alguien puede usar los tres. En realidad es una pregunta de marcar varias. Quedaría ¿con qué medios paga sus gastos? (puede marcar más de uno) Efectivo / Tarjeta / Transferencia. Da tres variables de 0 y 1, 3 columnas.

6. ¿Cuál es el ingreso mensual exacto de su hogar? (era la primera pregunta)

   Es una pregunta delicada y al estar al principio mucha gente puede dejar la encuesta. Además pedir el número exacto es difícil y no hace falta. La pasaría al final y la haría por tramos, ¿en cuál de estos tramos está el ingreso mensual de su hogar? Es ordinal, 1 columna.

## Qué aprendí

Cada pregunta termina siendo una o varias columnas, así que conviene pensar el cuestionario desde la tabla que se quiere tener al final. Y muchos problemas de los datos se generan acá, antes de cualquier código, con tramos que se pisan, preguntas sin período o de una sola opción cuando tendrían que ser de varias. En la encuesta del proyecto tuvimos algunos de estos mismos problemas con las preguntas de tiempo.
