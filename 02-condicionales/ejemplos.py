# ejemplos modulo 02: condicionales (if / elif / else)
# correlo con: python 02-condicionales/ejemplos.py

print("--- 1. Clasificar una nota ---")
nota = 6

# python revisa las condiciones de arriba hacia abajo y entra SOLO en la primera que sea True.
# fijate los dos puntos : al final y los 4 espacios adentro de cada bloque.
if nota >= 7:
    print(f"Nota {nota}: promocionado")
elif nota >= 4:
    print(f"Nota {nota}: aprobado (va a final)")
else:
    # el else es opcional, entra aca si ninguna de las de arriba se cumplio
    print(f"Nota {nota}: desaprobado")

print("\n--- 2. Numero par o impar usando % ---")
numero = 14
# si el resto de dividir por 2 es 0, el numero es par.
# ojo: para comparar igualdad se usa == (doble igual), nunca = solo.
if numero % 2 == 0:
    print(f"{numero} es par")
else:
    print(f"{numero} es impar")

print("\n--- 3. Operadores and / or / not ---")
edad = 17
tiene_autorizacion = True

# con "or" alcanza con que UNA de las dos condiciones sea True
# (con "and" se tendrian que cumplir las dos si o si)
if edad >= 18 or tiene_autorizacion:
    print("Puede hacer el tramite")
else:
    print("Necesita ser mayor o traer autorizacion")

# "not" da vuelta un booleano: not False -> True, not True -> False
llueve = False
if not llueve:
    print("Salimos a correr")

print("\n--- 4. Por que importa el orden en elif ---")
temperatura = 35
# aca preguntamos primero por el valor mas alto (>= 30).
# si pusieras >= 20 arriba de todo, con 35 grados entraria en >= 20 y nunca llegaria al >= 30.
if temperatura >= 30:
    print("Hace mucho calor")
elif temperatura >= 20:
    print("Esta agradable")
else:
    print("Hace fresco")
