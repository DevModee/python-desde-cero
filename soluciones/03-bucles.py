# soluciones modulo 03: bucles


def ejercicio_1():
    numero = int(input("Tabla de que numero? "))
    # range(1, 11) va del 1 al 10 inclusive (el 11 queda afuera)
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")


def ejercicio_2():
    total = 0.0
    cantidad = 0

    # pedimos el primer numero ANTES del while para poder evaluar la condicion
    numero = float(input("Ingresa un numero (0 para terminar): "))
    while numero != 0:
        total += numero
        cantidad += 1
        # volvemos a pedir adentro del while, sino quedaria un bucle infinito
        numero = float(input("Ingresa otro numero (0 para terminar): "))

    # chequeamos cantidad == 0 para evitar dividir por 0 (ZeroDivisionError)
    if cantidad == 0:
        print("No ingresaste ningun numero.")
    else:
        promedio = total / cantidad
        print(f"Cantidad: {cantidad}")
        print(f"Suma total: {total}")
        print(f"Promedio: {promedio:.2f}")


def ejercicio_3():
    nota = float(input("Ingresa una nota entre 1 y 10: "))
    # mientras la nota este fuera del rango valido, la seguimos pidiendo
    while nota < 1 or nota > 10:
        print("Nota invalida. Tiene que estar entre 1 y 10.")
        nota = float(input("Ingresa una nota entre 1 y 10: "))

    print(f"Nota cargada: {nota}")


def ejercicio_4():
    secreto = 42
    intentos_max = 5
    acerto = False  # bandera (flag) para saber al final si adivino o si se quedo sin intentos

    for intento in range(1, intentos_max + 1):
        numero = int(input(f"Intento {intento}/{intentos_max} - Adivina el numero: "))
        if numero == secreto:
            print(f"Acertaste en el intento {intento}!")
            acerto = True
            break  # corta el for para no seguir pidiendo intentos si ya gano
        elif numero < secreto:
            print("Es mas alto.")
        else:
            print("Es mas bajo.")

    if not acerto:
        print(f"Te quedaste sin intentos. El numero era {secreto}.")


def ejercicio_5():
    for n in range(1, 31):
        # importante: preguntar primero por multiplo de 3 Y 5.
        # si preguntaras primero por 3 solo, el 15 imprimiria "Fizz" y nunca llegaria a "FizzBuzz".
        if n % 3 == 0 and n % 5 == 0:
            print("FizzBuzz")
        elif n % 3 == 0:
            print("Fizz")
        elif n % 5 == 0:
            print("Buzz")
        else:
            print(n)


if __name__ == "__main__":
    # descomenta el ejercicio que quieras correr:
    # ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    # ejercicio_4()
    ejercicio_5()
