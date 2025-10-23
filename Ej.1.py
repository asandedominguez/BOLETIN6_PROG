asignaturas = ["Matemáticas","Física","Química","Historia","Lengua"]
notas = {}
for asignatura in asignaturas:
    nota = int(input(f"¿Que sacaste en {asignatura}?: "))
    notas[asignatura] = nota
for asignatura in asignaturas:
    print(f"Sacaste un {notas[asignatura]} en {asignatura}")