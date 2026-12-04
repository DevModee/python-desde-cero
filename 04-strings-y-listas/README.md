# 04 - strings y listas

## strings (texto)

podes agarrar letras sueltas por posicion (siempre arranca en 0):

```python
palabra = "Python"
palabra[0]    # "P"
palabra[-1]   # "n" (el ultimo)
len(palabra)  # 6
```

para cortar pedazos (slicing) usas `texto[inicio:fin]` (el fin no se incluye):

```python
palabra = "Programar"
palabra[:4]    # "Prog"
palabra[4:]    # "ramar"
palabra[::-1]  # "ramargorP" (al reves)
```

metodos que se usan todo el tiempo (devuelven un string nuevo, no modifican el original):
- `.strip()` saca espacios de las puntas
- `.lower()` / `.upper()` pasa a minuscula / mayuscula
- `.replace("a", "b")` reemplaza texto
- `.split(",")` corta el texto en una lista

## listas

van entre corchetes `[]` y guardan varios datos ordenados:

```python
notas = [7, 9, 4, 10]
notas[0]         # 7
notas[-1]        # 10
notas[2] = 6     # cambia el 4 por 6
notas.append(8)  # agrega 8 al final
len(notas)       # 5
```

recorrer una lista con `for`:

```python
materias = ["Algebra", "Analisis", "Programacion"]

for materia in materias:
    print(materia)
```

para ver si algo esta en la lista usas `in`:

```python
if "Programacion" in materias:
    print("esta")
```

tambien existen `sum(notas)`, `max(notas)`, `min(notas)` y `sorted(notas)`, pero esta bueno saber calcular el maximo y la suma con un `for` a mano porque en los primeros ejercicios te lo suelen pedir asi.

corre `ejemplos.py` y hace `ejercicios.py`. respuestas en [soluciones/04-strings-y-listas.py](../soluciones/04-strings-y-listas.py).
