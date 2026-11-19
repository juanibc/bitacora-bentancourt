"""Normalizar una clave de texto antes de unir tablas.

Para la computadora, "Ana@correo.com" y "ana@correo.com " son textos
distintos, y una unión por esa clave no los encuentra. Esta función pasa la
clave a minúsculas y le saca los espacios del principio y del final.
"""


def normalizar_clave(clave):
    """Devuelve la clave en minúsculas y sin espacios en los extremos.

    Si la clave es None (dato faltante), devuelve None.
    """
    if clave is None:
        return None
    return str(clave).strip().lower()


# Caso de prueba: si algo falla, assert da error.
if __name__ == "__main__":
    assert normalizar_clave("  Ana@Correo.com ") == "ana@correo.com"
    assert normalizar_clave("ana@correo.com") == "ana@correo.com"
    assert normalizar_clave(None) is None
    print("Pruebas OK")
