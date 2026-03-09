def es_primo(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True


def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado


def contar_vocales(texto):

    vocales = {"a":0,"e":0,"i":0,"o":0,"u":0}

    for letra in texto.lower():
        if letra in vocales:
            vocales[letra] += 1

    return vocales


def main():

    print("1. Número primo")
    print("2. Factorial")
    print("3. Contar vocales")

    opcion = int(input("Seleccione opción: "))

    if opcion == 1:

        num = int(input("Ingrese número: "))

        if es_primo(num):
            print("Es primo")
        else:
            print("No es primo")

    elif opcion == 2:

        num = int(input("Ingrese número: "))
        print("Factorial:", factorial(num))

    elif opcion == 3:

        texto = input("Ingrese texto: ")
        print(contar_vocales(texto))


if __name__ == "__main__":
    main()