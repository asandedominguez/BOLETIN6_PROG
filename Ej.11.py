calculo = 0
lista = []
for n in range (5):
    numero = int(input("Dame los números: "))
    lista.append(numero)
    calculo=(numero+calculo)
media = calculo/5
desviacion = 0
for numero in lista:
    desviacion += (numero-media)**2
c = (desviacion/5)**0.5
print("la media es: ",media)
print("La desviación típica es:", desviacion)
print(lista,sep=",")