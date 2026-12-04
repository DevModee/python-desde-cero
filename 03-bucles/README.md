# 03 - bucles

sirven para repetir codigo sin copiarlo 20 veces. hay dos: `for` y `while`.

## for con range

se usa cuando sabes cuantas vueltas queres dar:

```python
for i in range(5):
    print(i)
# imprime 0, 1, 2, 3, 4 (el 5 no entra)
```

variantes de `range`:
- `range(5)` -> 0, 1, 2, 3, 4
- `range(1, 6)` -> 1, 2, 3, 4, 5
- `range(0, 10, 2)` -> 0, 2, 4, 6, 8
- `range(5, 0, -1)` -> 5, 4, 3, 2, 1

## while

repite mientras la condicion sea `True`. sirve cuando no sabes cuantas vueltas va a dar (por ejemplo pedir numeros hasta que metan un 0):

```python
intento = ""
while intento != "python":
    intento = input("Palabra secreta: ")

print("Correcto")
```

si la condicion nunca pasa a `False` queda un bucle infinito. si te pasa en la consola lo cortas con `Ctrl + C`.

## contadores y acumuladores

aparecen en casi todos los ejercicios:
- contador: suma de a 1 (`cantidad += 1`)
- acumulador: suma valores (`total += numero`)

```python
total = 0
for n in range(1, 6):
    total += n
print(total)  # 15
```

`break` corta el bucle y sale. `continue` saltea el resto de la vuelta actual y pasa a la siguiente.

corre `ejemplos.py` y hace `ejercicios.py`. respuestas en [soluciones/03-bucles.py](../soluciones/03-bucles.py).
