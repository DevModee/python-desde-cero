# Soluciones del Modulo 03: Bucles


def ejercicio_1():
    numero = int(input("Tabla de que numero? "))
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")


def ejercicio_2():
    total = 0.0
    cantidad = 0

    numero = float(input("Ingresa un numero (0 para terminar): "))
    while numero != 0:
        total += numero
        cantidad += 1
        numero = float(input("Ingresa otro numero (0 para terminar): "))

    if cantidad == 0:
        print("No ingresaste ningun numero.")
    else:
        promedio = total / cantidad
        print(f"Cantidad: {cantidad}")
        print(f"Suma total: {total}")
        print(f"Promedio: {promedio:.2f}")


def ejercicio_3():
    nota = float(input("Ingresa una nota entre 1 y 10: "))
    while nota < 1 or nota > 10:
        print("Nota invalida. Tiene que estar entre 1 y 10.")
        nota = float(input("Ingresa una nota entre 1 y 10: "))

    print(f"Nota cargada: {nota}")


def ejercicio_4():
    secreto = 42
    intentos_max = 5
    acerto = False

    for intento in range(1, intentos_max + 1):
        numero = int(input(f"Intento {intento}/{intentos_max} - Adivina el numero: "))
        if numero == secreto:
            print(f"Acertaste en el intento {intento}!")
            acerto = True
            break
        elif numero < secreto:
            print("Es mas alto.")
        else:
            print("Es mas bajo.")

    if not acerto:
        print(f"Te quedaste sin intentos. El numero era {secreto}.")


def ejercicio_5():
    for n in range(1, 31):
        if n % 3 == 0 and n % 5 == 0:
            print("FizzBuzz")
        elif n % 3 == 0:
            print("Fizz")
        elif n % 5 == 0:
            print("Buzz")
        else:
            print(n)


if __name__ == "__main__":
    # Descomenta el ejercicio que quieras probar:
    # ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    # ejercicio_4()
    ejercicio_5()
