palabra = input("Dime una palabra: ")
if palabra == palabra[::-1]:
    print("Es un palíndromo")
else:
    print("No es un palíndromo")