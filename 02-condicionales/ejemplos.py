# Modulo 02: Ejemplos ejecutables
# Corre con: python 02-condicionales/ejemplos.py

print("--- 1. Clasificar una nota ---")
nota = 6
if nota >= 7:
    print(f"Nota {nota}: promocionado")
elif nota >= 4:
    print(f"Nota {nota}: aprobado (va a final)")
else:
    print(f"Nota {nota}: desaprobado")

print("\n--- 2. Numero par o impar usando % ---")
numero = 14
if numero % 2 == 0:
    print(f"{numero} es par")
else:
    print(f"{numero} es impar")

print("\n--- 3. Operadores and / or / not ---")
edad = 17
tiene_autorizacion = True

if edad >= 18 or tiene_autorizacion:
    print("Puede hacer el tramite")
else:
    print("Necesita ser mayor o traer autorizacion")

llueve = False
if not llueve:
    print("Salimos a correr")

print("\n--- 4. Por que importa el orden en elif ---")
temperatura = 35
if temperatura >= 30:
    print("Hace mucho calor")
elif temperatura >= 20:
    print("Esta agradable")
else:
    print("Hace fresco")
# Si pusieras >= 20 primero, con 35 grados entraria ahi y nunca llegaria al >= 30.
