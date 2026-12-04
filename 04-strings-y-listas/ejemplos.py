# Modulo 04: Ejemplos ejecutables
# Corre con: python 04-strings-y-listas/ejemplos.py

print("--- 1. Indices y slicing en strings ---")
lenguaje = "Python"
print("Primera letra:", lenguaje[0])
print("Ultima letra:", lenguaje[-1])
print("Primeras 3:", lenguaje[:3])
print("Al reves:", lenguaje[::-1])

print("\n--- 2. Metodos de strings ---")
entrada = "   si   "
limpia = entrada.strip().lower()
print(f"Original: '{entrada}' -> Limpia: '{limpia}'")

frase = "python es muy bueno para empezar"
palabras = frase.split(" ")
print("Lista de palabras:", palabras)
print("Cantidad de palabras:", len(palabras))

print("\n--- 3. Listas basicas ---")
gastos = [1500, 3200, 800]
gastos.append(2500)
print("Gastos:", gastos)
print("Cantidad:", len(gastos))

print("\n--- 4. Recorrer una lista y calcular maximo a mano ---")
mayor = gastos[0]
total = 0
for g in gastos:
    total += g
    if g > mayor:
        mayor = g

print(f"Total: ${total} | Mayor gasto: ${mayor}")

print("\n--- 5. Filtrar elementos a una lista nueva ---")
gastos_grandes = []
for g in gastos:
    if g >= 2000:
        gastos_grandes.append(g)

print("Gastos >= $2000:", gastos_grandes)
