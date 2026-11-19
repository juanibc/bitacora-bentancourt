# Acentos rotos al leer un archivo

Al leer un CSV, las palabras con tilde o ñ aparecen mal, por ejemplo "Economía" se ve como "EconomÃ­a", o directamente da un error de decodificación.

Pasa porque un archivo es una secuencia de bytes, y la codificación dice cómo pasar esos bytes a letras. En UTF-8 una letra sin tilde ocupa 1 byte, pero la í o la ñ ocupan 2. En latin-1 todas ocupan 1. Si el archivo se guardó en una y se lee con la otra, las letras especiales salen mal.

Lo vi revisando una columna de texto después de leer, y estudiando la clase de carga de datos para el parcial.

    print(len("Economia".encode("utf-8")))   # 8 bytes
    print(len("Economía".encode("utf-8")))   # 9 bytes, la í ocupa 2
    print(len("Economía".encode("latin-1"))) # 8 bytes

Qué aprendí: probar primero con UTF-8, y si falla o salen caracteres raros, probar con latin-1. En Python es encoding="latin-1" y en R locale = locale(encoding = "latin1").
