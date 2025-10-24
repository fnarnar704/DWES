# Ejercicio 5: Subcadena
# Pide al usuario que ingrese una frase larga. Luego, pide que ingrese dos números para seleccionar una subcadena desde el índice de inicio hasta el índice de fin, e imprime la subcadena seleccionada.

cadena = input("Ingrese una frase larga: ")
num1 = int(input("Ingrese un número de inicio: "))
num2 = int(input("Ingrese un número de fin: "))

print(cadena[num1:num2])