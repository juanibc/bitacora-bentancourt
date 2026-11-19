# R contra Python: lo que hago en Python no siempre vale en R

**Cómo se manifiesta.** Estoy acostumbrado a Python y, al pasar a R, escribía
cosas que en Python están bien y en R dan otro resultado o un error. Lo peor
es cuando no da error: el código corre, pero hace otra cosa.

**Cómo lo detecté.** Comparando los mismos ejercicios resueltos en los dos
lenguajes, al estudiar para el parcial.

| | Python | R |
|---|---|---|
| Primer elemento | `x[0]` | `x[1]` |
| Asignar | `x = 5` | `x <- 5` |
| Valor faltante | `NaN` o `None` | `NA` |
| Carpeta actual | `Path.cwd()` | `getwd()` |
| Leer un CSV | `pd.read_csv("a.csv")` | `read_csv("a.csv")` |
| Encadenar pasos | `df.query(...).groupby(...)` | `df \|> filter(...) \|> group_by(...)` |
| Bloques | indentación | llaves `{ }` |

**El que más me costó: el índice.** En Python `x[0]` es el primer elemento.
En R, `x[0]` no da error: devuelve un vector vacío.

```r
x <- c(10, 20, 30)
x[0]   # numeric(0): vacío, sin error
x[1]   # 10
```

**Qué aprendí.** Cuando cambio de lenguaje, revisar el resultado con un caso
chico donde sé qué tiene que dar, en lugar de confiar en que "corrió".
