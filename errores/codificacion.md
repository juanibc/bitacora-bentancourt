# Codificación: acentos rotos al leer un archivo

**Cómo se manifiesta.** Al leer un CSV, las palabras con tilde o ñ aparecen
mal: "Economía" se ve como "EconomÃ­a", o la lectura falla con un error de
decodificación.

**Por qué pasa.** Un archivo es una secuencia de bytes, y la codificación dice
cómo traducir esos bytes a caracteres. En UTF-8, una letra sin tilde ocupa
1 byte, pero "í" o "ñ" ocupan 2. En latin-1 todos ocupan 1 byte. Si el archivo
se guardó en una codificación y se lee con la otra, los caracteres especiales
se traducen mal.

**Cómo lo detecté.** Revisando los valores de una columna de texto después de
leer, y estudiando la clase de carga de datos para el parcial.

```python
print(len("Economia".encode("utf-8")))  # 8 bytes
print(len("Economía".encode("utf-8")))  # 9 bytes: la í ocupa 2
print(len("Economía".encode("latin-1")))  # 8 bytes
```

**Qué aprendí.** Intentar primero con UTF-8 y, si falla o se ven caracteres
raros, probar con latin-1 (`encoding="latin-1"` en Python,
`locale = locale(encoding = "latin1")` en R).
