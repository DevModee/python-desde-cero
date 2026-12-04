# soluciones modulo 04: strings y listas


def ejercicio_1():
    # pasamos todo a minuscula una sola vez asi no tenemos que chequear "AEIOU" aparte
    frase = input("Escribi una frase: ").lower()
    vocales = "aeiou"
    cantidad = 0

    # un for sobre un string lo recorre letra por letra
    for letra in frase:
        if letra in vocales:
            cantidad += 1

    print(f"Cantidad de vocales: {cantidad}")


def ejercicio_2():
    palabra = input("Escribi una palabra: ").strip().lower()
    al_reves = palabra[::-1]  # slicing con paso -1 da vuelta el string

    if palabra == al_reves:
        print(f"'{palabra}' es palindromo.")
    else:
        print(f"'{palabra}' NO es palindromo.")


def ejercicio_3():
    notas = []
    for i in range(1, 6):
        nota = float(input(f"Nota {i}: "))
        notas.append(nota)

    # inicializamos mayor y menor con el primer elemento de la lista, no con 0
    total = 0.0
    mayor = notas[0]
    menor = notas[0]
    aprobadas = []

    for n in notas:
        total += n
        if n > mayor:
            mayor = n
        if n < menor:
            menor = n
        if n >= 4:
            aprobadas.append(n)

    promedio = total / len(notas)
    print(f"Notas: {notas}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Mas alta: {mayor} | Mas baja: {menor}")
    print(f"Aprobadas: {aprobadas}")


def ejercicio_4():
    nombres = ["ana", "juan", "ana", "pedro", "juan", "sofia", "ana"]
    sin_repetidos = []

    # recorremos la lista original y solo agregamos el nombre si todavia no estaba en la nueva
    for nombre in nombres:
        if nombre not in sin_repetidos:
            sin_repetidos.append(nombre)

    print("Original:", nombres)
    print("Sin repetidos:", sin_repetidos)


def ejercicio_5():
    compras = []

    # while True corre para siempre hasta que el usuario elija la opcion 4 y ejecutemos break
    while True:
        print("\n1. Agregar producto")
        print("2. Ver lista")
        print("3. Eliminar producto")
        print("4. Salir")
        opcion = input("Elegi una opcion: ").strip()

        if opcion == "1":
            prod = input("Producto a agregar: ").strip()
            if prod:  # evita agregar texto vacio si el usuario solo apreto Enter
                compras.append(prod)
                print(f"Agregado: {prod}")
        elif opcion == "2":
            if not compras:  # una lista vacia se evalua como False en un if
                print("La lista esta vacia.")
            else:
                # enumerate(..., start=1) te da el numero de orden (1, 2, 3...) junto con el producto
                for i, prod in enumerate(compras, start=1):
                    print(f"  {i}. {prod}")
        elif opcion == "3":
            prod = input("Producto a eliminar: ").strip()
            # chequeamos con "in" antes de remove(), sino remove() tira error si no existe
            if prod in compras:
                compras.remove(prod)
                print(f"Eliminado: {prod}")
            else:
                print(f"'{prod}' no esta en la lista.")
        elif opcion == "4":
            print("Chau!")
            break
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    # descomenta el ejercicio que quieras correr:
    # ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    ejercicio_4()
    # ejercicio_5()
