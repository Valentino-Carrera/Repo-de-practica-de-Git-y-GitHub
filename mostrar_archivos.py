with open("archivo_saludo.txt", "r", encoding="utf-8") as archivo:
    saludo = archivo.read()

with open("archivo_despedida.txt", "r", encoding="utf-8") as archivo:
    despedida = archivo.read()

print(saludo)
print(despedida)