# Modulo 01: Ejemplos ejecutables
# Corre este archivo con: python 01-variables-y-datos/ejemplos.py
# Despues cambia algunos valores y volvelo a correr para ver que pasa.

print("--- 1. Variables y tipos ---")
nombre = "Mateo"
edad = 18
promedio = 8.5
aprobado = True

print(nombre, type(nombre))
print(edad, type(edad))
print(promedio, type(promedio))
print(aprobado, type(aprobado))

print("\n--- 2. Operaciones numericas ---")
a = 10
b = 3
print(f"{a} + {b} = {a + b}")
print(f"{a} / {b} = {a / b:.2f}")  # :.2f muestra solo 2 decimales
print(f"{a} // {b} = {a // b} (division entera)")
print(f"{a} % {b} = {a % b} (resto)")
print(f"{a} ** {b} = {a ** b} (potencia)")

print("\n--- 3. Texto vs Numero ---")
texto_a = "2"
texto_b = "2"
print("Sumando strings '2' + '2':", texto_a + texto_b)
print("Convirtiendo a int:", int(texto_a) + int(texto_b))

print("\n--- 4. Actualizar una variable ---")
puntos = 0
puntos = puntos + 10
puntos += 5  # Atajo equivalente a: puntos = puntos + 5
print(f"Puntos finales: {puntos}")
