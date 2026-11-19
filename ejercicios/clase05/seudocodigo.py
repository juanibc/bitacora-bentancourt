# Clase 5: del seudocódigo al código

temperaturas = [18, 22, 15, 25, 30]

# Forma 1: un for, como en el seudocódigo
vector_filtrado = []
for temp in temperaturas:
    if temp > 20:
        vector_filtrado.append(temp)
print(vector_filtrado)

# Forma 2: comprensión de listas
vector_filtrado_2 = [temp for temp in temperaturas if temp > 20]
print(vector_filtrado_2)

# Forma 3: con pandas
import pandas as pd

serie = pd.Series(temperaturas)
print(serie[serie > 20])
