# 06 - diccionarios y tuplas

## diccionarios (`dict`)

un diccionario guarda datos en pares `clave: valor` entre llaves `{}`. en vez de buscar por numero de posicion como en las listas, buscas por nombre de clave.

```python
alumno = {
    "nombre": "Mateo",
    "edad": 18,
    "carrera": "Sistemas"
}

print(alumno["nombre"])          # "Mateo"
alumno["edad"] = 19              # modifica un valor
alumno["promedio"] = 8.5         # agrega una clave nueva
```

si pedis `alumno["telefono"]` y esa clave no existe, python tira `KeyError`. para evitarlo podes usar `.get()`:

```python
alumno.get("telefono", "sin cargar")  # devuelve "sin cargar" en vez de tirar error
```

recorrer un diccionario con `.items()`:

```python
for clave, valor in alumno.items():
    print(f"{clave}: {valor}")
```

tambien es re comun tener una **lista de diccionarios** (por ejemplo, una lista de alumnos o de productos).

## tuplas (`tuple`)

son parecidas a las listas, pero van entre parentesis `()` y **no se pueden modificar** una vez creadas (no tienen `.append()` ni podes cambiar un elemento). sirven para datos fijos como coordenadas `(x, y)` o para devolver mas de un valor desde una funcion.

```python
punto = (10, 20)
x, y = punto  # desempaquetado: x = 10, y = 20
```

corre `ejemplos.py` y hace `ejercicios.py`. respuestas en [soluciones/06-diccionarios-y-tuplas.py](../soluciones/06-diccionarios-y-tuplas.py).
