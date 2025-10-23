vocales = ["a","e","i","o","u"]
palabras = input("Dime una palabra: ")
for vocal in vocales:
    numero = palabras.count(vocal)
    print(f"{vocal} aparece {numero} veces")