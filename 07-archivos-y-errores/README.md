# 07 - archivos y manejo de errores

## try / except

cuando el usuario mete algo inesperado (por ejemplo escribe `"hola"` donde pediste `int(input(...))` o intenta abrir un archivo que no existe), el programa se corta con un error.

con `try / except` atrapas ese error y decidís que hacer sin que el programa explote:

```python
try:
    edad = int(input("Edad: "))
    print(f"Tenes {edad} anios")
except ValueError:
    print("Eso no es un numero valido")
```

los errores que mas vas a atrapar al principio:
- `ValueError`: no se pudo convertir un valor (ej. `int("abc")`)
- `ZeroDivisionError`: intento de dividir por 0
- `FileNotFoundError`: el archivo que queres leer no existe

## leer y escribir archivos con `with open`

siempre conviene usar `with open(...)` porque cierra el archivo automaticamente cuando termina el bloque, aunque haya un error.

modos principales:
- `"r"` (read): leer un archivo que ya existe
- `"w"` (write): escribir (si ya existia, lo pisa entero; si no existe, lo crea)
- `"a"` (append): agregar al final sin borrar lo que ya tenia

```python
# escribir
with open("notas.txt", "w", encoding="utf-8") as archivo:
    archivo.write("primera linea\n")
    archivo.write("segunda linea\n")

# leer linea por linea
with open("notas.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        print(linea.strip())  # strip() saca el salto de linea \n del final
```

con archivos `.csv` simples (valores separados por coma) podes leer linea por linea y usar `linea.strip().split(",")` para separar las columnas.

corre `ejemplos.py` y hace `ejercicios.py`. respuestas en [soluciones/07-archivos-y-errores.py](../soluciones/07-archivos-y-errores.py).
