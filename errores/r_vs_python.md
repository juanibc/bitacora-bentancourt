# R contra Python

Estoy acostumbrado a Python y cuando pasaba a R escribía cosas que en Python están bien y en R dan otro resultado o un error. Lo peor es cuando no da error y el código corre igual, pero hace otra cosa. Me di cuenta comparando los mismos ejercicios en los dos lenguajes, estudiando para el parcial.

Las diferencias que más me hicieron equivocar:

- El primer elemento: en Python es x[0], en R es x[1].
- Asignar: en Python x = 5, en R x <- 5 (aunque R también acepta =).
- El faltante: en Python NaN o None, en R NA.
- La carpeta actual: en Python Path.cwd(), en R getwd().
- Leer un CSV: en Python pd.read_csv("a.csv"), en R read_csv("a.csv").
- Los bloques: en Python se marcan con la sangría, en R con llaves.

La que más me costó fue la del índice. En R, x[0] no da error, devuelve un vector vacío:

    x <- c(10, 20, 30)
    x[0]   # numeric(0), vacío y sin error
    x[1]   # 10

Qué aprendí: cuando cambio de lenguaje, probar con un caso chico donde ya sé qué tiene que dar, en vez de confiar en que corrió.
