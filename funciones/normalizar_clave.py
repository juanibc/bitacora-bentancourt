# Normalizar una clave antes de unir tablas
# "Ana@correo.com" y "ana@correo.com " son textos distintos para la
# computadora, y una unión por esa clave no los encuentra.
# Esta función pasa la clave a minúsculas y le saca los espacios de los costados.


def normalizar_clave(clave):
    """Devuelve la clave en minúsculas y sin espacios. Si falta, devuelve None."""
    if clave is None:
        return None
    return str(clave).strip().lower()


# Prueba: si algo está mal, assert da error
assert normalizar_clave("  Ana@Correo.com ") == "ana@correo.com"
assert normalizar_clave("ana@correo.com") == "ana@correo.com"
assert normalizar_clave(None) is None
print("Pruebas OK")
