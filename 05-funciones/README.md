# 05 - funciones

una funcion es un bloque de codigo con nombre que podes reutilizar las veces que quieras en vez de repetir lo mismo.

se define con `def`:

```python
def saludar(nombre):
    print(f"Hola {nombre}")

saludar("Lucas")
saludar("Sofi")
```

## return vs print (clave entender esto)

- `print()` solo muestra algo en la pantalla, pero no devuelve nada que puedas guardar en una variable.
- `return` devuelve un resultado para que el resto del programa lo use (y corta la funcion en ese punto).

```python
def sumar(a, b):
    return a + b

resultado = sumar(4, 6)  # resultado vale 10
print(resultado * 2)     # 20
```

si en vez de `return` hubieras puesto `print(a + b)`, `resultado` valdria `None`.

## parametros por defecto

podes darle un valor por defecto a un parametro por si no te lo pasan al llamar la funcion:

```python
def aplicar_descuento(precio, porcentaje=10):
    return precio * (1 - porcentaje / 100)

aplicar_descuento(1000)      # usa 10% -> 900.0
aplicar_descuento(1000, 25)  # usa 25% -> 750.0
```

## variables locales (scope)

las variables que creas adentro de una funcion existen solo ahi adentro. afuera no se ven. es mejor pasar los datos por parametros y devolver con `return` en vez de depender de variables de afuera.

corre `ejemplos.py` y hace `ejercicios.py`. respuestas en [soluciones/05-funciones.py](../soluciones/05-funciones.py).
