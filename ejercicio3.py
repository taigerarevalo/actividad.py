def main():

    inicio = int(input("Número inicial: "))
    iteraciones = int(input("Número de iteraciones: "))

    if iteraciones < 0:
        print("Error: número negativo")
        return

    fibonacci = [0, 1]

    for i in range(2, iteraciones):
        siguiente = fibonacci[i-1] + fibonacci[i-2]
        fibonacci.append(siguiente)

    print("Lista generada:", fibonacci)
    print("Cantidad de términos:", len(fibonacci))
    print("Último valor:", fibonacci[-1])


if __name__ == "__main__":
    main()