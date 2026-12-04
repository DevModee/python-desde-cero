# ejemplos modulo 06: diccionarios y tuplas
# correlo con: python 06-diccionarios-y-tuplas/ejemplos.py

print("--- 1. Diccionario basico ---")
# cada clave apunta a un valor (puede ser str, int, float, lista, otro dict, etc.)
persona = {
    "nombre": "Lucas",
    "edad": 19,
    "ciudad": "Buenos Aires",
}

print("Nombre:", persona["nombre"])

# modificar una clave existente y agregar una nueva se escriben igual
persona["edad"] = 20
persona["materias"] = ["Algebra", "Programacion"]

# .get(clave, valor_por_defecto) evita que el programa explote con KeyError si la clave no existe
print("Telefono:", persona.get("telefono", "no cargado"))

print("\n--- 2. Recorrer un diccionario ---")
# .items() devuelve cada par (clave, valor) en cada vuelta del for
for clave, valor in persona.items():
    print(f"  {clave} -> {valor}")

print("\n--- 3. Contar frecuencias con un diccionario ---")
# patron super util: contar cuantas veces aparece cada palabra
palabras = ["python", "git", "python", "linux", "git", "python"]
conteo = {}

for p in palabras:
    # si "p" todavia no esta en conteo, get(p, 0) devuelve 0 y le sumamos 1
    conteo[p] = conteo.get(p, 0) + 1

print("Conteo:", conteo)

print("\n--- 4. Lista de diccionarios ---")
# asi se suele representar una tabla o conjunto de registros en python
productos = [
    {"nombre": "Mouse", "precio": 15000},
    {"nombre": "Teclado", "precio": 32000},
    {"nombre": "Auriculares", "precio": 25000},
]

total = 0
for prod in productos:
    print(f"{prod['nombre']}: ${prod['precio']}")
    total += prod["precio"]
print(f"Total: ${total}")

print("\n--- 5. Tuplas y desempaquetado ---")
# una tupla no se puede modificar despues de crearla (si haces coord[0] = 5 tira TypeError)
coordenada = (10, 25)
x, y = coordenada  # desempaquetado: asigna cada valor a su variable en una sola linea
print(f"x={x}, y={y}")

# las funciones pueden devolver varios valores juntos usando una tupla
def minimo_y_maximo(lista):
    return (min(lista), max(lista))

chico, grande = minimo_y_maximo([4, 9, 1, 7])
print(f"Minimo: {chico} | Maximo: {grande}")
