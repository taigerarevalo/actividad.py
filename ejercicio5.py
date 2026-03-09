
def main():

    usuarios = []

    while True:

        nombre = input("Nombre: ")
        while len(nombre) < 3:
            print("Nombre inválido")
            nombre = input("Nombre: ")

        edad = int(input("Edad: "))
        while edad < 0 or edad > 120:
            print("Edad inválida")
            edad = int(input("Edad: ")) 

        correo = input("Correo: ")
        while "@" not in correo or (".com" not in correo and "edu.co" not in correo):
            print("Correo inválido")
            correo = input("Correo: ")

        usuarios.append([nombre, edad, correo])

        print("Usuarios guardados:", usuarios)

        salir = input("¿Agregar otro usuario? (s/n): ")

        if salir.lower() != "s":
            break


if __name__ == "__main__":
    main()