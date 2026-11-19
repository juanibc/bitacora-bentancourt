# Faltantes disfrazados: el -99 que entra en las cuentas

**Cómo se manifiesta.** Algunas bases marcan los datos faltantes con un
número imposible, como `-99`, en lugar de dejar la celda vacía. Si al leer el
archivo no se declara, ese `-99` se trata como un valor real: el promedio baja
y el mínimo da -99.

**Cómo lo detecté.** Mirando el mínimo y el máximo de cada variable después de
leer. Una edad de -99 no puede existir.

**Ejemplo.**

```python
import io
import pandas as pd

texto = "id,edad\n1,20\n2,-99\n3,22\n"
mal = pd.read_csv(io.StringIO(texto))
bien = pd.read_csv(io.StringIO(texto), na_values=[-99])

print(mal["edad"].mean())   # -19.0: el -99 entra en la cuenta
print(bien["edad"].mean())  # 21.0: el -99 queda como faltante
```

En R es el argumento `na` de `read_csv()`:
`read_csv("archivo.csv", na = c("", "NA", "-99"))`.

**Qué aprendí.** Después de leer cualquier base, revisar mínimos y máximos, y
leer el diccionario para saber qué código usa para "sin dato".
