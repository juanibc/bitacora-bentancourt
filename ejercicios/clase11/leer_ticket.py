# Clase 11: leer la foto de un ticket con IA (Groq)
#
# Antes de correrlo:
# 1. Sacar una clave gratis en https://console.groq.com (API Keys)
# 2. Guardarla en un archivo clave_groq.txt en esta misma carpeta
#    (ese archivo no se sube a GitHub, está en el .gitignore)
# 3. pip install requests pandas

import base64
from pathlib import Path

import pandas as pd
import requests

AQUI = Path(__file__).parent
CLAVE = (AQUI / "clave_groq.txt").read_text().strip()
MODELO = "qwen/qwen3.8-27b"
URL = "https://api.groq.com/openai/v1/chat/completions"

INSTRUCCION = """Transcribí los ítems de este ticket de compra.
Respondé solo con una tabla CSV, sin ningún otro texto, con dos columnas:
descripcion,monto
- monto con punto decimal y sin separador de miles
- no incluyas SUBTOTAL, IVA, TOTAL, EFECTIVO, CAMBIO ni TARJETA
- si algo no se puede leer, dejalo vacío, no lo inventes"""

# La foto se manda como texto en base64
foto = (AQUI / "ticket.jpg").read_bytes()
foto_base64 = base64.b64encode(foto).decode("ascii")
print(len(foto), len(foto_base64))

cuerpo = {
    "model": MODELO,
    "temperature": 0,
    "max_tokens": 800,
    "messages": [{
        "role": "user",
        "content": [
            {"type": "text", "text": INSTRUCCION},
            {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + foto_base64}},
        ],
    }],
}

respuesta = requests.post(URL, headers={"Authorization": "Bearer " + CLAVE}, json=cuerpo, timeout=120)
print(respuesta.status_code)
if respuesta.status_code != 200:
    print(respuesta.text)
    raise SystemExit()

texto = respuesta.json()["choices"][0]["message"]["content"]
print(texto)

# Guardar la respuesta como CSV y leerla con pandas
texto = texto.replace("```csv", "").replace("```", "").strip()
(AQUI / "ticket.csv").write_text(texto + "\n", encoding="utf-8")
tabla = pd.read_csv(AQUI / "ticket.csv")
print(tabla)

# Comparar con el total del ticket, que es 50.00
print(tabla["monto"].sum())
