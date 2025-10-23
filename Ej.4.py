asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = {}
for asignatura in asignaturas:
    nota = int(input(f"¿Qué sacaste en {asignatura}?: "))
    notas[asignatura] = nota
print("Tienes que repetir: ")
for asignatura in asignaturas:
    if notas[asignatura] <5:
        print (asignatura)