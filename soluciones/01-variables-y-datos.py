# soluciones modulo 01: variables y datos
# cada ejercicio esta metido en un "def" (una funcion) solo para que no corran los 5 juntos.
# si queres probar uno, descomenta la llamada abajo de todo.


def ejercicio_1():
    x = 5
    y = 2
    x = x + y               # x pasa de 5 a 7
    print(x)                # imprime 7 (el valor guardado en x)
    print("x + y")          # esta entre comillas, asi que imprime el texto literal "x + y"
    print(str(x) + str(y))  # str() pasa los numeros a texto, asi que pega "7" + "2" = "72"


def ejercicio_2():
    # el bug original era que input() devuelve texto (str) y no se puede hacer "20" + 5.
    # convirtiendo con int() ya podemos sumar, y con f-string lo imprimimos sin problema.
    edad = int(input("Cuantos anios tenes? "))
    futura = edad + 5
    print(f"En 5 anios vas a tener {futura}")


def ejercicio_3():
    # usamos float() en vez de int() porque las notas pueden tener decimales (ej 7.5)
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))
    # los parentesis son clave: sin parentesis python dividiria solo n3 por 3
    promedio = (n1 + n2 + n3) / 3
    print(f"Tu promedio es: {promedio:.2f}")


def ejercicio_4():
    cuenta = float(input("Total de la cuenta ($): "))
    personas = int(input("Cuantas personas son? "))
    propina_pct = float(input("Porcentaje de propina (ej. 10): "))

    # por ejemplo, si propina_pct es 10 -> 1 + 10/100 = 1.10 (suma el 10%)
    total_con_propina = cuenta * (1 + propina_pct / 100)
    cada_uno = total_con_propina / personas

    print(f"Total con propina: ${total_con_propina:.2f}")
    print(f"Cada uno pone: ${cada_uno:.2f}")


def ejercicio_5():
    total_minutos = int(input("Cantidad total de minutos: "))
    horas = total_minutos // 60   # cuantas veces enteras entra 60 en total_minutos
    minutos = total_minutos % 60  # los minutos que sobran despues de sacar las horas enteras
    print(f"{horas} horas y {minutos} minutos")


if __name__ == "__main__":
    # descomenta el ejercicio que quieras correr:
    ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    # ejercicio_4()
    # ejercicio_5()
