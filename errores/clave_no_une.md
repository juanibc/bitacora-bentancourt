# Una clave escrita distinto no une, y no da error

**Cómo se manifiesta.** Al unir dos tablas por una clave de texto (un nombre,
un código o un correo), un registro que está en las dos tablas queda sin
correspondencia. La unión no da ningún error: simplemente deja faltantes en
las columnas de la otra tabla.

**Por qué pasa.** Para la computadora, `Ana@correo.com` y `ana@correo.com` son
textos distintos. Lo mismo con un espacio al final.

```python
import pandas as pd

a = pd.DataFrame({"clave": ["Ana@correo.com", "beto@correo.com"], "edad": [20, 21]})
b = pd.DataFrame({"clave": ["ana@correo.com", "beto@correo.com "], "nota": [8, 9]})

print(a.merge(b, on="clave", how="left"))  # nota queda NaN en las dos filas
```

**Cómo lo detecté.** Contando, después de la unión, cuántas filas tenían
datos de las dos tablas y comparándolo con lo esperado.

**Qué aprendí.** Antes de unir, normalizar la clave: pasar a minúsculas y
sacar espacios (ver `funciones/normalizar_clave.py`). Y después de unir,
contar siempre cuántas filas quedaron con y sin correspondencia (ver
`recetas/unir_y_verificar.md`).
