# Ejercicio 9: Extensiones de archivos
# Almacene el nombre de un archivo en una variable y asegúrese de que el nombre incluya la extensión, como .txt o .png. Utilice removesuffix() para mostrar el nombre del archivo sin la extensión, como ocurre con algunos exploradores de archivos.

nombre_archivo = "documento.txt"
nombre_sin_extension = nombre_archivo.removesuffix(".txt")
print(nombre_sin_extension)
