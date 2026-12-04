# soluciones modulo 05: funciones


def celsius_a_fahrenheit(c):
    return c * 9 / 5 + 32


def es_mayor_de_edad(edad):
    # edad >= 18 ya evalua a True o False, no hace falta escribir if/else
    return edad >= 18


def calcular_promedio(notas):
    # siempre conviene chequear lista vacia antes de dividir por len(notas)
    if not notas:
        return 0
    return sum(notas) / len(notas)


def contar_letra(texto, letra):
    # pasamos los dos a minuscula para que "A" y "a" cuenten igual
    texto = texto.lower()
    letra = letra.lower()
    cantidad = 0
    for caracter in texto:
        if caracter == letra:
            cantidad += 1
    return cantidad


def filtrar_pares(numeros):
    pares = []
    for n in numeros:
        if n % 2 == 0:
            pares.append(n)
    return pares


if __name__ == "__main__":
    # probamos las 5 funciones con assert: si algo estuviera mal, salta AssertionError
    assert celsius_a_fahrenheit(0) == 32
    assert celsius_a_fahrenheit(100) == 212

    assert es_mayor_de_edad(18) is True
    assert es_mayor_de_edad(15) is False

    assert calcular_promedio([6, 8, 10]) == 8
    assert calcular_promedio([]) == 0

    assert contar_letra("Programacion", "a") == 2
    assert contar_letra("Python", "z") == 0

    assert filtrar_pares([1, 2, 3, 4, 5, 6]) == [2, 4, 6]
    assert filtrar_pares([1, 3, 5]) == []

    print("Todas las soluciones del modulo 05 pasaron los asserts!")
