# 01 - variables y datos

una variable es un nombre donde guardas un dato para usarlo despues:

```python
nombre = "Lucas"
edad = 18
altura = 1.76
es_estudiante = True
```

el `=` aca no es igualdad matematica, es asignacion: guarda lo de la derecha en el nombre de la izquierda.

los 4 tipos basicos:
- `int`: enteros (`18`, `-5`, `0`)
- `float`: decimales con punto, no coma (`1.76`, `9.5`)
- `str`: texto entre comillas (`"hola"`, `'python'`)
- `bool`: `True` o `False` (con mayuscula al principio)

si queres ver de que tipo es algo usas `type(variable)`.

cuentas basicas:
```python
a = 10
b = 3

a + b   # 13
a - b   # 7
a * b   # 30
a / b   # 3.3333... (siempre float)
a // b  # 3 (division entera)
a % b   # 1 (resto de la division, sirve mucho para saber si un numero es par)
a ** b  # 1000 (potencia)
```

para imprimir texto mezclado con variables lo mas comodo es usar f-strings (una `f` antes de las comillas):

```python
nombre = "Sofi"
edad = 19
print(f"Hola {nombre}, el anio que viene cumplis {edad + 1}")
```

con `input()` pedis un dato por teclado. ojo porque `input()` SIEMPRE devuelve texto (`str`), aunque escribas un numero. si haces `"2" + "2"` te da `"22"`, no `4`. por eso para hacer cuentas hay que pasarlo a numero con `int()` o `float()`:

```python
x = int(input("Numero 1: "))
y = int(input("Numero 2: "))
print(x + y)
```

corre `ejemplos.py` y despues proba hacer `ejercicios.py`. las respuestas estan en [soluciones/01-variables-y-datos.py](../soluciones/01-variables-y-datos.py).
