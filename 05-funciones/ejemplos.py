# ejemplos modulo 05: funciones (def, parametros, return)
# correlo con: python 05-funciones/ejemplos.py

print("--- 1. Funcion simple con return ---")
# a y b son parametros (los datos que recibe la funcion)
def calcular_area_rectangulo(base, altura):
    area = base * altura  # "area" es una variable local: existe solo adentro de esta funcion
    return area           # devuelve el resultado al que la llamo

# podemos guardar lo que devuelve en una variable y seguir haciendo cuentas
a1 = calcular_area_rectangulo(5, 3)
a2 = calcular_area_rectangulo(10, 2)
print(f"Area 1: {a1} | Area 2: {a2} | Total: {a1 + a2}")

print("\n--- 2. Diferencia entre print y return ---")
def doble_con_print(n):
    print(n * 2)  # solo imprime, no devuelve nada (devuelve None)

def doble_con_return(n):
    return n * 2  # devuelve el valor para poder usarlo

x = doble_con_print(5)    # imprime 10, pero x queda en None
y = doble_con_return(5)   # no imprime nada, pero y vale 10
print("x vale:", x)
print("y vale:", y, "| y + 1 =", y + 1)

print("\n--- 3. Parametro con valor por defecto ---")
# si no pasan "porcentaje", usa 10 automaticamente
def precio_final(precio, porcentaje=10):
    return precio * (1 - porcentaje / 100)

print("Con descuento por defecto (10%):", precio_final(2000))
print("Con descuento de 25%:", precio_final(2000, 25))

print("\n--- 4. Funcion que devuelve True o False ---")
# muy util para dejar los if mucho mas legibles
def es_par(numero):
    return numero % 2 == 0  # la comparacion ya da True o False directo

for n in range(1, 6):
    if es_par(n):
        print(f"{n} es par")

print("\n--- 5. Probar una funcion con assert ---")
# assert chequea que una condicion sea True; si falla, python te avisa con AssertionError.
# sirve mucho para verificar tus propias funciones rapido.
assert calcular_area_rectangulo(4, 5) == 20
assert es_par(8) is True
assert es_par(7) is False
print("Todos los asserts pasaron bien!")
