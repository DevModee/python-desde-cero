# ejemplos modulo 03: bucles (for y while)
# correlo con: python 03-bucles/ejemplos.py

print("--- 1. for con range ---")
# range(1, 6) genera 1, 2, 3, 4, 5 (el segundo numero NO entra)
# en cada vuelta la variable "i" toma el siguiente valor
for i in range(1, 6):
    print(f"Vuelta numero {i}")

print("\n--- 2. Cuenta regresiva ---")
# el tercer parametro de range(inicio, fin, paso) dice de a cuanto avanza.
# con -1 va restando de a 1 hasta antes de llegar a 0 (5, 4, 3, 2, 1)
for n in range(5, 0, -1):
    print(n)
print("Despegue!")  # esta linea no tiene sangria, asi que corre una sola vez cuando termina el for

print("\n--- 3. Contador y acumulador ---")
# patron clasico: arrancas dos variables en 0 ANTES del bucle y las vas actualizando adentro
suma_pares = 0      # acumulador (va sumando valores)
cantidad_pares = 0  # contador (va sumando de a 1)

for n in range(1, 11):  # del 1 al 10 inclusive
    if n % 2 == 0:
        suma_pares += n
        cantidad_pares += 1

print(f"Hay {cantidad_pares} pares y suman {suma_pares}")

print("\n--- 4. while con contador ---")
# while repite mientras la condicion siga siendo True.
# siempre tiene que haber algo adentro que modifique la variable (energia -= 1),
# sino queda un bucle infinito (si pasa, lo frenas con Ctrl + C).
energia = 3
while energia > 0:
    print(f"Jugando... energia restante: {energia}")
    energia -= 1
print("Sin energia!")

print("\n--- 5. break y continue ---")
for n in range(1, 10):
    if n == 3:
        continue  # saltea el resto de esta vuelta (no imprime el 3) y sigue con el 4
    if n == 7:
        break     # corta el bucle entero en seco cuando llega al 7
    print(n)
