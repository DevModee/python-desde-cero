# Modulo 03: Ejemplos ejecutables
# Corre con: python 03-bucles/ejemplos.py

print("--- 1. for con range ---")
for i in range(1, 6):
    print(f"Vuelta numero {i}")

print("\n--- 2. Cuenta regresiva ---")
for n in range(5, 0, -1):
    print(n)
print("Despegue!")

print("\n--- 3. Contador y acumulador ---")
# Sumar solo los numeros pares del 1 al 10 y contar cuantos son
suma_pares = 0
cantidad_pares = 0

for n in range(1, 11):
    if n % 2 == 0:
        suma_pares += n
        cantidad_pares += 1

print(f"Hay {cantidad_pares} pares y suman {suma_pares}")

print("\n--- 4. while con contador ---")
energia = 3
while energia > 0:
    print(f"Jugando... energia restante: {energia}")
    energia -= 1
print("Sin energia!")

print("\n--- 5. break y continue ---")
for n in range(1, 10):
    if n == 3:
        continue  # Saltea el 3
    if n == 7:
        break     # Corta cuando llega al 7
    print(n)
