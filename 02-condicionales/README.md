# 02 - condicionales

sirven para que el programa haga una cosa u otra segun una condicion (`True` o `False`).

```python
nota = 7

if nota >= 7:
    print("Promocionaste")
elif nota >= 4:
    print("Aprobaste, vas a final")
else:
    print("Desaprobado")
```

cosas a tener en cuenta:
- siempre van dos puntos `:` al final del `if`, `elif` y `else`.
- lo que va adentro tiene que tener 4 espacios (o un tab, pero no mezcles).
- en un `if / elif / else` entra solo al primero que se cumple y saltea el resto, asi que el orden importa.

operadores para comparar:
- `==` igual (doble igual, no uno solo)
- `!=` distinto
- `>`, `<`, `>=`, `<=`

para juntar condiciones usas `and` (se tienen que cumplir las dos), `or` (con una alcanza) y `not` (invierte):

```python
edad = 20
tiene_entrada = True

if edad >= 18 and tiene_entrada:
    print("Pasa")
else:
    print("No puede entrar")
```

ojo con escribir `if dia == "sabado" or "domingo":` porque esta mal, hay que repetir la comparacion: `if dia == "sabado" or dia == "domingo":`.

corre `ejemplos.py` y hace `ejercicios.py`. respuestas en [soluciones/02-condicionales.py](../soluciones/02-condicionales.py).
