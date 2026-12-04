# ejercicios modulo 07
# las respuestas estan en soluciones/07-archivos-y-errores.py


# 1) pedir entero seguro:
# escribi una funcion pedir_entero(mensaje) que use while + try/except ValueError
# para pedirle un numero entero al usuario hasta que ingrese uno valido
# (si escribe "hola" o "3.5", avisa y vuelve a pedir sin romperse).


# 2) division segura:
# pedi dos numeros y mostra la division. usa try/except para manejar tanto
# ValueError (si meten letras) como ZeroDivisionError (si el segundo es 0).


# 3) diario / notas en txt:
# pedi frases al usuario en un while hasta que escriba "salir",
# y anda guardando cada frase como una linea nueva en "mis_notas.txt" (modo "a").
# al salir, abri el archivo en modo "r" y mostra todas las lineas guardadas.


# 4) contar lineas y palabras de un archivo:
# escribi una funcion contar_archivo(ruta) que abra un .txt y devuelva
# una tupla (cantidad_lineas, cantidad_palabras).
# si el archivo no existe, atrapa FileNotFoundError, avisa y devolve (0, 0).


# 5) leer notas desde un csv simple:
# crea un archivo "notas.csv" con estas lineas:
#   nombre,nota
#   Ana,8
#   Juan,5
#   Sofi,9
#   Leo,3
# despues leelo en python (salteando la primera linea), calcula el promedio
# y mostra quien tuvo la nota mas alta.
