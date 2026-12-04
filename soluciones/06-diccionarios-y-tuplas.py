# soluciones modulo 06: diccionarios y tuplas


def ejercicio_1():
    contacto = {
        "nombre": input("Nombre: ").strip(),
        "telefono": input("Telefono: ").strip(),
        "email": input("Email: ").strip(),
    }

    for clave, valor in contacto.items():
        print(f"{clave}: {valor}")


def ejercicio_2():
    precios = {"cafe": 2500, "medialuna": 900, "jugo": 2200, "tostado": 4500}
    pedido = input("Que producto buscas? ").strip().lower()

    # si la clave no existe, get() devuelve None en vez de tirar KeyError
    precio = precios.get(pedido)
    if precio is None:
        print("No tenemos ese producto.")
    else:
        print(f"El {pedido} sale ${precio}")


def ejercicio_3():
    frase = input("Escribi una frase: ").strip().lower()
    # split() sin argumentos corta por cualquier cantidad de espacios
    palabras = frase.split()
    conteo = {}

    for p in palabras:
        conteo[p] = conteo.get(p, 0) + 1

    print(conteo)


def ejercicio_4():
    alumnos = [
        {"nombre": "Ana", "nota": 8},
        {"nombre": "Juan", "nota": 4},
        {"nombre": "Sofi", "nota": 9},
        {"nombre": "Leo", "nota": 3},
    ]

    suma_notas = 0
    print("Aprobados:")
    for alumno in alumnos:
        suma_notas += alumno["nota"]
        if alumno["nota"] >= 4:
            print(f"  - {alumno['nombre']} ({alumno['nota']})")

    promedio = suma_notas / len(alumnos)
    print(f"Promedio general: {promedio:.2f}")


def dividir_con_resto(a, b):
    # devolvemos una tupla de dos valores
    return (a // b, a % b)


def ejercicio_5():
    # desempaquetamos la tupla devuelta por la funcion directo en dos variables
    cociente, resto = dividir_con_resto(17, 5)
    print(f"17 dividido 5 -> cociente: {cociente}, resto: {resto}")


if __name__ == "__main__":
    # descomenta el ejercicio que quieras correr:
    # ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    ejercicio_4()
    ejercicio_5()
