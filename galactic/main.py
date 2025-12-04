import auth
import visitors
import artifacts

def menu_principal():
    
    menu = ("GALACTIC LIBRARY KEEPER - MENU\n"
    "1. Módulo de Visitantes Intergalácticos\n"
    "2. Módulo de Artefactos Recuperados\n"
    "3. Salir\n")

    print (menu)

def main():
    if auth.login():
        while True:
            try:
                menu_principal()
                seleccion = int(input("Seleccione una opción del 1-3: "))
                if seleccion == 1:
                    visitors.menu_visitantes()
                elif seleccion == 2:
                    artifacts.menu_artefactos()
                elif seleccion == 3:
                    print("Saliendo del programa...")
                    break
                else:
                    print("Opción no válida, seleccione una opción del 1 al 3\n")
            except ValueError:
                print("Entrada no válida, ingrese un número entre 1 y 3\n")

main()
    