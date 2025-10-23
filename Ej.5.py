letras = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","ñ","o","p","q","r","s","t","u","v","w","x","y","z"]
sin = []
for letra in range(len(letras)):
    if (letra + 1) % 3!= 0:
        sin.append(letras[letra])
print(sin)