# ejemplos modulo 01: variables, tipos de datos y cuentas
# correlo con: python 01-variables-y-datos/ejemplos.py
# proba cambiar los valores y volverlo a correr para ver como cambia la salida

print("--- 1. Variables y tipos ---")
# python detecta el tipo solo segun lo que guardes, no hace falta declararlo antes
nombre = "Mateo"     # str (texto, siempre entre comillas simples o dobles)
edad = 18            # int (numero entero, sin coma ni punto)
promedio = 8.5       # float (numero con decimales, siempre con punto)
aprobado = True      # bool (True o False, ojo que la primera letra va en mayuscula)

# type() te dice que tipo tiene esa variable en este momento
print(nombre, type(nombre))
print(edad, type(edad))
print(promedio, type(promedio))
print(aprobado, type(aprobado))

print("\n--- 2. Operaciones numericas ---")
# \n al principio del texto mete un salto de linea (renglon vacio) antes de imprimir
a = 10
b = 3
print(f"{a} + {b} = {a + b}")
print(f"{a} / {b} = {a / b:.2f}")          # / siempre devuelve float; :.2f recorta a 2 decimales
print(f"{a} // {b} = {a // b} (division entera)")  # // se queda solo con la parte entera (tira decimales)
print(f"{a} % {b} = {a % b} (resto)")              # % da el resto de la division (clave para pares/impares)
print(f"{a} ** {b} = {a ** b} (potencia)")         # ** es elevado a la potencia

print("\n--- 3. Texto vs Numero ---")
# ojo con esto: si sumas dos strings con +, python los pega uno atras del otro
texto_a = "2"
texto_b = "2"
print("Sumando strings '2' + '2':", texto_a + texto_b)  # da "22"

# para sumar matematicamente tenes que convertirlos primero con int() o float()
# esto pasa todo el tiempo con input(), porque input() siempre devuelve texto
print("Convirtiendo a int:", int(texto_a) + int(texto_b))  # da 4

print("\n--- 4. Actualizar una variable ---")
# podes usar el valor viejo de una variable para calcular el nuevo
puntos = 0
puntos = puntos + 10  # ahora puntos vale 10
puntos += 5           # atajo para escribir lo mismo que puntos = puntos + 5 (tambien sirve -=, *=, /=)
print(f"Puntos finales: {puntos}")
