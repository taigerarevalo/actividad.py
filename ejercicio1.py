def main():

    nombre = input("Nombre del estudiante: ")
    edad = int(input("Edad: "))
    estado = input("Estado (activo/inactivo): ")

    materias = []
    notas = {}

    for i in range(3):
        materia = input("Ingrese materia: ")
        nota = float(input("Ingrese nota (0.0 - 5.0): "))

        while nota < 0 or nota > 5:
            print("Nota inválida")
            nota = float(input("Ingrese nota válida: "))

        materias.append(materia)
        notas[materia] = nota

    promedio = sum(notas.values()) / len(notas)

    mejor = max(notas, key=notas.get)
    peor = min(notas, key=notas.get)

    print("\nPromedio:", promedio)
    print("Mejor materia:", mejor, notas[mejor])
    print("Peor materia:", peor, notas[peor])

    if promedio >= 3.0:
        print("El estudiante APRUEBA")
    else:
        print("El estudiante REPRUEBA")


if __name__ == "__main__":
    main()