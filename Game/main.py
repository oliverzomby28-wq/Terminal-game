"""Punto de entrada. Ejecuta:  python3 Game/main.py"""

import personaje as modulo_personaje
from economia import Tienda
from inventory import CATALOGO


def pedir_cantidad(mensaje):
    """Pide un número al jugador hasta que escriba uno válido."""
    while True:
        respuesta = input(mensaje).strip()
        if respuesta.isdigit() and int(respuesta) > 0:
            return int(respuesta)
        print("Ingresa un número entero mayor que 0.")


def mostrar_menu():
    print("\n¿Qué quieres hacer?")
    print("1. Ver personaje")
    print("2. Jugar")
    print("3. Ver inventario")
    print("4. Ver tienda")
    print("5. Comprar")
    print("6. Vender")
    print("7. Agregar dinero")
    print("8. Quitar dinero")
    print("9. Salir")
    

def main():
    print("Bienvenido a el juego del apocalipsis.")

    jugador = modulo_personaje.crear_personaje()
    tienda = Tienda(CATALOGO)
    jugador.mostrar()

    while True:
        mostrar_menu()
        opcion = input("Ingresa el número de la opción: ").strip()

        if opcion == "1":
            jugador.mostrar()

        elif opcion == "2":
            jugador.inventario.mostrar()

        elif opcion == "3":
            tienda.mostrar_catalogo()

        elif opcion == "4":
            nombre = input("¿Qué quieres comprar? ")
            _, mensaje = tienda.comprar(nombre, jugador.dinero, jugador.inventario)
            print(mensaje)
            jugador.dinero.mostrar_dinero()

        elif opcion == "5":
            nombre = input("¿Qué quieres vender? ")
            _, mensaje = tienda.vender(nombre, jugador.dinero, jugador.inventario)
            print(mensaje)
            jugador.dinero.mostrar_dinero()

        elif opcion == "6":
            cantidad = pedir_cantidad("Ingresa la cantidad de dinero a agregar: ")
            jugador.dinero.agregar_dinero(cantidad)
            jugador.dinero.mostrar_dinero()

        elif opcion == "7":
            cantidad = pedir_cantidad("Ingresa la cantidad de dinero a quitar: ")
            if jugador.dinero.quitar_dinero(cantidad):
                print(f"Se han quitado {cantidad} monedas de oro.")
            else:
                print("No tienes suficiente dinero.")
            jugador.dinero.mostrar_dinero()

        elif opcion == "8":
            print("Gracias por jugar.")
            break

        else:
            print("Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
