import re
import sys
import os

# --- CONFIGURACIÓN ---
ARCHIVO_ENTRADA = "texto.txt"   # Cambia esto por el nombre de tu archivo
ARCHIVO_SALIDA  = "texto_out.txt"

# Si se pasa un argumento por consola, úsalo como archivo de entrada
if len(sys.argv) > 1:
    ARCHIVO_ENTRADA = sys.argv[1]
if len(sys.argv) > 2:
    ARCHIVO_SALIDA = sys.argv[2]

# Verifica que el archivo existe
if not os.path.exists(ARCHIVO_ENTRADA):
    print(f"❌ No se encontró el archivo: {ARCHIVO_ENTRADA}")
    sys.exit(1)

# Expresión regular para detectar líneas de tiempo (ej: 00:00:03,210 --> 00:00:04,560)
patron_tiempo = re.compile(r"^\d{2}:\d{2}:\d{2}[,\.]\d{3}\s*-->\s*\d{2}:\d{2}:\d{2}[,\.]\d{3}")

lineas_texto = []

with open(ARCHIVO_ENTRADA, "r", encoding="utf-8") as f:
    for linea in f:
        linea_limpia = linea.rstrip("\n").strip()

        # Saltar líneas vacías
        if linea_limpia == "":
            continue

        # Saltar líneas que son solo números (enumeración del subtítulo)
        if linea_limpia.isdigit():
            continue

        # Saltar líneas de tiempo
        if patron_tiempo.match(linea_limpia):
            continue

        # Lo que queda es texto del subtítulo
        lineas_texto.append(linea_limpia)

# Guardar resultado
with open(ARCHIVO_SALIDA, "w", encoding="utf-8") as f:
    f.write("\n".join(lineas_texto) + "\n")

print(f"✅ Listo! Se extrajeron {len(lineas_texto)} líneas de texto.")
print(f"📄 Resultado guardado en: {ARCHIVO_SALIDA}")
