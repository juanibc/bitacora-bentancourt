# Clase 14: comprobar en pandas los ejercicios 58 a 60 (uniones)

import pandas as pd

vuelos = pd.DataFrame({
    "vuelo": [1, 2, 3, 4, 5],
    "carrier": ["UA", "AA", "B6", "UA", "DL"],
    "dest": ["IAH", "MIA", "SJU", "ORD", "ATL"],
    "dep_delay": [2, -4, 33, 0, -6],
})
aerolineas = pd.DataFrame({
    "carrier": ["UA", "AA", "B6"],
    "name": ["United Air Lines Inc.", "American Airlines Inc.", "JetBlue Airways"],
})
aeropuertos = pd.DataFrame({
    "faa": ["IAH", "MIA", "ORD", "ATL"],
    "name": ["George Bush Intercontinental", "Miami Intl", "Chicago Ohare Intl",
             "Hartsfield Jackson Atlanta Intl"],
})


# EJERCICIO 58

print(vuelos.merge(aerolineas, on="carrier", how="left"))
print(len(vuelos.merge(aerolineas, on="carrier", how="inner")))


# EJERCICIO 59: en vuelos la clave es dest y en aeropuertos es faa

print(vuelos.merge(aeropuertos, left_on="dest", right_on="faa", how="left"))
print(len(vuelos.merge(aeropuertos, left_on="dest", right_on="faa", how="inner")))

# Las dos uniones juntas: suffixes cambia los nombres de las dos columnas name
completa = vuelos.merge(aerolineas, on="carrier", how="left")
completa = completa.merge(aeropuertos, left_on="dest", right_on="faa", how="left",
                          suffixes=("_aerolinea", "_aeropuerto"))
print(completa.columns)


# EJERCICIO 60

vuelos_60 = pd.DataFrame({"vuelo": [1, 2, 3], "origin": ["EWR", "EWR", "JFK"], "hour": [5, 6, 5]})
clima = pd.DataFrame({"origin": ["EWR", "EWR", "JFK", "JFK"], "hour": [5, 6, 5, 6], "visib": [10, 2, 10, 0.5]})

# a) clave origin y hour
print(vuelos_60.merge(clima, on=["origin", "hour"], how="left"))

# b) clave solo origin
print(vuelos_60.merge(clima, on="origin", how="left"))

# Para ir más lejos: sin la fila JFK, 5
clima_2 = clima.drop(2)
print(vuelos_60.merge(clima_2, on=["origin", "hour"], how="left"))
print(vuelos_60.merge(clima_2, on=["origin", "hour"], how="inner"))
