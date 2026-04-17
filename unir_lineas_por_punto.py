import sys
import os

# --- CONFIGURACIÓN ---
ARCHIVO_ENTRADA = "texto_out.txt"  # Cambia esto por el nombre de tu archivo
ARCHIVO_SALIDA  = "texto_final.txt"

# Si se pasan argumentos por consola, úsalos
if len(sys.argv) > 1:
    ARCHIVO_ENTRADA = sys.argv[1]
if len(sys.argv) > 2:
    ARCHIVO_SALIDA = sys.argv[2]

# Verifica que el archivo existe
if not os.path.exists(ARCHIVO_ENTRADA):
    print(f"❌ No se encontró el archivo: {ARCHIVO_ENTRADA}")
    sys.exit(1)

with open(ARCHIVO_ENTRADA, "r", encoding="utf-8") as f:
    lineas = [linea.rstrip("\n").strip() for linea in f]

# Unir todas las líneas con espacio, luego separar por punto
texto_unido = " ".join(linea for linea in lineas if linea)

# Insertar salto de línea después de cada punto seguido de espacio y mayúscula,
# o simplemente después de cada punto final de oración
resultado = []
buffer = ""

for char in texto_unido:
    buffer += char
    if char == ".":
        resultado.append(buffer.strip())
        buffer = ""

# Si quedó algo sin punto al final, también lo agregamos
if buffer.strip():
    resultado.append(buffer.strip())

# Unir con saltos de línea
texto_final = "\n".join(resultado)

with open(ARCHIVO_SALIDA, "w", encoding="utf-8") as f:
    f.write(texto_final + "\n")

print(f"✅ Listo! Se generaron {len(resultado)} líneas (una por oración).")
print(f"📄 Resultado guardado en: {ARCHIVO_SALIDA}")
