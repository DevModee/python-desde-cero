# Soluciones del Modulo 01: Variables y datos
# Cada ejercicio esta en su propia funcion para que no corran todos juntos.
# Si queres probar uno, descomenta la llamada abajo de todo.


def ejercicio_1():
    # x pasa a valer 7 (5 + 2)
    # "x + y" esta entre comillas, asi que imprime literal: x + y
    # str(7) + str(2) concatena texto: "72"
    x = 5
    y = 2
    x = x + y
    print(x)              # 7
    print("x + y")        # x + y
    print(str(x) + str(y))  # 72


def ejercicio_2():
    edad = int(input("Cuantos anios tenes? "))
    futura = edad + 5
    print(f"En 5 anios vas a tener {futura}")


def ejercicio_3():
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))
    promedio = (n1 + n2 + n3) / 3
    print(f"Tu promedio es: {promedio:.2f}")


def ejercicio_4():
    cuenta = float(input("Total de la cuenta ($): "))
    personas = int(input("Cuantas personas son? "))
    propina_pct = float(input("Porcentaje de propina (ej. 10): "))

    total_con_propina = cuenta * (1 + propina_pct / 100)
    cada_uno = total_con_propina / personas

    print(f"Total con propina: ${total_con_propina:.2f}")
    print(f"Cada uno pone: ${cada_uno:.2f}")


def ejercicio_5():
    total_minutos = int(input("Cantidad total de minutos: "))
    horas = total_minutos // 60
    minutos = total_minutos % 60
    print(f"{horas} horas y {minutos} minutos")


if __name__ == "__main__":
    # Descomenta el ejercicio que quieras probar:
    ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    # ejercicio_4()
    # ejercicio_5()
