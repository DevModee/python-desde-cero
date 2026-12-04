# ejemplos modulo 07: try/except y archivos txt/csv
# correlo con: python 07-archivos-y-errores/ejemplos.py

from pathlib import Path

print("--- 1. try / except con conversion y division ---")
# probamos dividir dos valores; si alguno falla, atrapamos el error especifico
casos = [("10", "2"), ("10", "0"), ("hola", "2")]

for a_txt, b_txt in casos:
    try:
        a = int(a_txt)
        b = int(b_txt)
        resultado = a / b
        print(f"{a} / {b} = {resultado}")
    except ValueError:
        print(f"Error de valor con ({a_txt}, {b_txt}): no es un numero entero")
    except ZeroDivisionError:
        print(f"Error con ({a_txt}, {b_txt}): no se puede dividir por cero")

print("\n--- 2. Escribir, agregar y leer un archivo .txt ---")
# guardamos el archivo de prueba al lado de este script
ruta_txt = Path(__file__).parent / "prueba_temp.txt"

# modo "w" crea el archivo (o lo pisa si ya existia). encoding="utf-8" evita problemas con tildes/enie.
with open(ruta_txt, "w", encoding="utf-8") as f:
    f.write("Comprar pan\n")
    f.write("Estudiar Python\n")

# modo "a" agrega lineas al final sin borrar las anteriores
with open(ruta_txt, "a", encoding="utf-8") as f:
    f.write("Practicar Git\n")

# modo "r" abre solo para lectura
with open(ruta_txt, "r", encoding="utf-8") as f:
    for numero, linea in enumerate(f, start=1):
        # cada linea leida trae un "\n" al final, strip() lo limpia
        print(f"  {numero}. {linea.strip()}")

# borramos el archivo temporal para no dejar basura en la carpeta
ruta_txt.unlink()

print("\n--- 3. Leer un archivo que no existe sin que explote ---")
try:
    with open("archivo_que_no_existe.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("El archivo no existe (atrapado con FileNotFoundError).")

print("\n--- 4. Parsear lineas estilo CSV con split(',') ---")
# un csv es texto plano donde cada columna va separada por coma
lineas_csv = [
    "nombre,nota",
    "Ana,8",
    "Juan,6",
    "Sofi,9",
]

# lineas_csv[1:] saltea el encabezado ("nombre,nota")
for linea in lineas_csv[1:]:
    nombre, nota_txt = linea.split(",")
    print(f"Alumno: {nombre} | Nota: {int(nota_txt)}")
