# Ejercicio 8: Eliminar espacios de nombres
# Use una variable para representar el nombre de una persona y añada algunos caracteres de espacio en blanco al principio y al final del nombre. Asegúrese de usar cada una de las tres funciones, lstrip(), rstrip() y strip(), al menos una vez. Imprima el nombre una vez, de modo que los espacios en blanco hayan sido eliminados correctamente.

nombre = "    Francisco  Naranjo "

print(nombre.lstrip())
print(nombre.rstrip())
print(nombre.strip())