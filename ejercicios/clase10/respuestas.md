# Clase 10: ¿el tránsito ensucia el aire?

Código: transito_y_aire.py. El gráfico queda en la carpeta graficos.

Esta no es una consigna escrita de la profe. Seguí la idea del ejemplo de clase, más simple, con los datos de Tres Cruces en junio de 2024.

## Correlación con el tránsito

- Tránsito y NO2: 0.59
- Tránsito y PM2.5: -0.02

El NO2 sube cuando hay más tránsito. El PM2.5 no tiene relación con el tránsito.

## El día típico

Promediando cada hora del día, el tránsito y el NO2 suben y bajan más o menos juntos: los dos están bajos de madrugada y altos de tarde. El PM2.5 va por otro lado, el máximo lo tiene a la noche, a las 21 (37.5), cuando el tránsito ya bajó.

## Con el tránsito de horas antes

Correlación del NO2 con el tránsito de la misma hora y de 1, 2 y 3 horas antes:

- misma hora: 0.59
- 1 hora antes: 0.60
- 2 horas antes: 0.54
- 3 horas antes: 0.46

La más alta es con el tránsito de una hora antes, aunque la diferencia es chica.

Qué aprendí:

Que dos cosas tengan correlación no quiere decir que una cause la otra. Acá parte de la correlación puede venir solo de que el tránsito y el NO2 tienen el mismo ritmo diario, como también lo tiene la luz del sol. Y con shift se puede comparar una variable con lo que pasó horas antes, lo que tiene sentido porque el aire tarda en reaccionar.
