# soluciones modulo 02: condicionales


def ejercicio_1():
    numero = int(input("Ingresa un numero entero: "))
    # si no es mayor a 0 ni menor a 0, no queda otra que sea 0 (por eso va en else)
    if numero > 0:
        print("Es positivo")
    elif numero < 0:
        print("Es negativo")
    else:
        print("Es cero")


def ejercicio_2():
    numero = int(input("Ingresa un numero entero: "))
    # todo numero par dividido por 2 tiene resto 0
    if numero % 2 == 0:
        print(f"{numero} es par")
    else:
        print(f"{numero} es impar")


def ejercicio_3():
    monto = float(input("Monto de la compra ($): "))
    # strip().lower() limpia espacios y mayusculas para que "SI", "Si" o " si " funcionen igual.
    # == "si" devuelve True o False y lo guardamos directo en la variable booleana "efectivo".
    efectivo = input("Paga en efectivo? (si/no): ").strip().lower() == "si"

    # preguntamos primero por el caso mas exigente (las dos condiciones con "and")
    if monto >= 50000 and efectivo:
        descuento_pct = 15
    elif monto >= 50000 or efectivo:
        descuento_pct = 5
    else:
        descuento_pct = 0

    descuento = monto * (descuento_pct / 100)
    total = monto - descuento
    print(f"Descuento aplicado: {descuento_pct}% (${descuento:.2f})")
    print(f"Total a pagar: ${total:.2f}")


def ejercicio_4():
    a = float(input("Numero 1: "))
    b = float(input("Numero 2: "))
    c = float(input("Numero 3: "))

    # usamos >= y no solo > por si hay dos numeros iguales empatando arriba
    if a >= b and a >= c:
        mayor = a
    elif b >= a and b >= c:
        mayor = b
    else:
        mayor = c

    print(f"El mayor es: {mayor}")


def ejercicio_5():
    anio = int(input("Ingresa un anio: "))

    # divisible por 4 y NO por 100, o directamente divisible por 400
    if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
        print(f"{anio} es bisiesto")
    else:
        print(f"{anio} NO es bisiesto")


if __name__ == "__main__":
    # descomenta el ejercicio que quieras correr:
    # ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    # ejercicio_4()
    # ejercicio_5()
    print("Descomenta un ejercicio en soluciones/02-condicionales.py para probarlo.")
