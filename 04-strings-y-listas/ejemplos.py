# ejemplos modulo 04: strings y listas
# correlo con: python 04-strings-y-listas/ejemplos.py

print("--- 1. Indices y slicing en strings ---")
# en python siempre se cuenta desde 0:
# P(0) y(1) t(2) h(3) o(4) n(5)
lenguaje = "Python"
print("Primera letra:", lenguaje[0])
print("Ultima letra:", lenguaje[-1])    # los indices negativos cuentan desde el final (-1 es el ultimo)
print("Primeras 3:", lenguaje[:3])      # [:3] toma desde el 0 hasta antes del 3 (indices 0, 1 y 2)
print("Al reves:", lenguaje[::-1])      # paso -1 recorre el texto de atras para adelante

print("\n--- 2. Metodos de strings ---")
# los metodos se pueden encadenar uno atras del otro.
# esto sirve mucho con input() para que "  SI " y "si" se traten igual.
entrada = "   si   "
limpia = entrada.strip().lower()  # strip() saca espacios de las puntas, lower() pasa a minuscula
print(f"Original: '{entrada}' -> Limpia: '{limpia}'")

# split(" ") corta el texto cada vez que encuentra un espacio y devuelve una lista de palabras
frase = "python es muy bueno para empezar"
palabras = frase.split(" ")
print("Lista de palabras:", palabras)
print("Cantidad de palabras:", len(palabras))  # len() sirve tanto para strings como para listas

print("\n--- 3. Listas basicas ---")
# las listas van entre corchetes [] y pueden cambiar de tamanio
gastos = [1500, 3200, 800]
gastos.append(2500)  # append() agrega un elemento al final de la lista
print("Gastos:", gastos)
print("Cantidad:", len(gastos))

print("\n--- 4. Recorrer una lista y calcular maximo a mano ---")
# arrancamos suponiendo que el mayor es el primero de la lista (gastos[0]),
# no 0, porque si la lista tuviera numeros negativos 0 daria mal.
mayor = gastos[0]
total = 0
for g in gastos:  # en cada vuelta, "g" toma un valor de la lista
    total += g
    if g > mayor:
        mayor = g  # si encontramos uno mas grande, actualizamos "mayor"

print(f"Total: ${total} | Mayor gasto: ${mayor}")

print("\n--- 5. Filtrar elementos a una lista nueva ---")
# patron muy comun: crear una lista vacia [] e ir metiendo con append() solo lo que cumple una condicion
gastos_grandes = []
for g in gastos:
    if g >= 2000:
        gastos_grandes.append(g)

print("Gastos >= $2000:", gastos_grandes)
