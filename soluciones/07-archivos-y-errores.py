# soluciones modulo 07: archivos y manejo de errores

from pathlib import Path


def pedir_entero(mensaje):
    # while True + try/except es el patron clasico para validar entradas del usuario
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Eso no es un numero entero valido. Proba de nuevo.")


def ejercicio_1():
    edad = pedir_entero("Ingresa tu edad: ")
    print(f"Edad cargada: {edad}")


def ejercicio_2():
    try:
        a = float(input("Dividendo: "))
        b = float(input("Divisor: "))
        print(f"Resultado: {a / b:.2f}")
    except ValueError:
        print("Tenes que ingresar numeros validos.")
    except ZeroDivisionError:
        print("No se puede dividir por cero.")


def ejercicio_3():
    ruta = Path("mis_notas.txt")

    # modo "a" crea el archivo si no existe y agrega al final sin borrar lo viejo
    with open(ruta, "a", encoding="utf-8") as f:
        while True:
            frase = input("Escribi una nota ('salir' para terminar): ").strip()
            if frase.lower() == "salir":
                break
            if frase:
                f.write(frase + "\n")

    print("\nNotas guardadas:")
    with open(ruta, "r", encoding="utf-8") as f:
        for i, linea in enumerate(f, start=1):
            print(f"  {i}. {linea.strip()}")


def contar_archivo(ruta):
    try:
        lineas = 0
        palabras = 0
        with open(ruta, "r", encoding="utf-8") as f:
            for linea in f:
                lineas += 1
                palabras += len(linea.split())
        return (lineas, palabras)
    except FileNotFoundError:
        print(f"No se encontro el archivo: {ruta}")
        return (0, 0)


def ejercicio_5():
    # usamos un archivo temporal al lado de este script para que se pueda correr sin preparar nada
    ruta_csv = Path(__file__).parent / "notas_temp.csv"
    contenido = "nombre,nota\nAna,8\nJuan,5\nSofi,9\nLeo,3\n"
    ruta_csv.write_text(contenido, encoding="utf-8")

    total = 0
    cantidad = 0
    mejor_nombre = ""
    mejor_nota = -1

    with open(ruta_csv, "r", encoding="utf-8") as f:
        next(f)  # saltea la primera linea (el encabezado "nombre,nota")
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            nombre, nota_txt = linea.split(",")
            nota = float(nota_txt)
            total += nota
            cantidad += 1
            if nota > mejor_nota:
                mejor_nota = nota
                mejor_nombre = nombre

    ruta_csv.unlink()  # limpiamos el archivo temporal

    promedio = total / cantidad
    print(f"Promedio: {promedio:.2f}")
    print(f"Mejor nota: {mejor_nombre} ({mejor_nota})")


if __name__ == "__main__":
    # descomenta el ejercicio que quieras correr:
    # ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    print("Prueba contar_archivo inexistente:", contar_archivo("no_existe.txt"))
    ejercicio_5()
