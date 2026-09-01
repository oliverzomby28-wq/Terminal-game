"""El personaje del jugador: su personalidad, su rol y lo que lleva encima."""

from economia import Dinero
from inventory import Inventario

DINERO_INICIAL = 100
VIDA_INICIAL = 100


class Personalidad:
    name = "Sin personalidad"
    descripcion = "sin bonus lol"
    probabilidad_de_escapar = 0.0
    bonus_de_daño = 0


class Valiente(Personalidad):
    name = "valiente"
    descripcion = "El valiente tiene mas probabilidad de hacer mas daño"
    probabilidad_de_escapar = 0.4
    bonus_de_daño = 0.50


class Inteligente(Personalidad):
    name = "inteligente"
    descripcion = "El inteligente tiene mas probalidad de escapar"
    probabilidad_de_escapar = 0.50
    bonus_de_daño = 0.15


class Agresivo(Personalidad):
    name = "agresivo"
    descripcion = "El agresivo tiene mas probabilidad de hacer mas daño"
    probabilidad_de_escapar = 0.2
    bonus_de_daño = 0.75


class Sigiloso(Personalidad):
    name = "sigiloso"
    descripcion = "El sigiloso tiene mas probabilidad de escapar"
    probabilidad_de_escapar = 0.75
    bonus_de_daño = 0.10


class Rol:
    name = "Sin rol"
    descripcion = "sin bonus lol"
    bonus_de_daño = 0
    bonus_de_curacion = 0


class Medico(Rol):
    name = "medico"
    descripcion = "El medico tiene mas probabilidad de curarse"
    bonus_de_curacion = 0.50


class Soldado(Rol):
    name = "soldado"
    descripcion = "El soldado tiene mas probabilidad de hacer mas daño"
    bonus_de_daño = 0.50


class Bombero(Rol):
    name = "bombero"
    descripcion = "El bombero tiene mas probabilidad de curarse"
    bonus_de_curacion = 0.50


class Mecanico(Rol):
    name = "mecanico"
    descripcion = "El mecanico tiene mas probabilidad de hacer mas daño"
    bonus_de_daño = 0.50


PERSONALIDADES = [Valiente, Inteligente, Agresivo, Sigiloso]
ROLES = [Medico, Soldado, Bombero, Mecanico]


class Personaje:
    """El personaje es el dueño de su dinero y de su inventario.

    Así la tienda solo trabaja con personaje.dinero y personaje.inventario,
    y no hace falta pasar variables sueltas por todo el juego.
    """

    def __init__(self, nombre, personalidad, rol):
        self.nombre = nombre
        self.personalidad = personalidad
        self.rol = rol
        self.vida = VIDA_INICIAL
        self.dinero = Dinero(DINERO_INICIAL)
        self.inventario = Inventario()

    @property
    def bonus_de_daño(self):
        return self.personalidad.bonus_de_daño + self.rol.bonus_de_daño

    @property
    def bonus_de_curacion(self):
        return self.rol.bonus_de_curacion

    def mostrar(self):
        print(f"\n--- {self.nombre} ---")
        print(f"  Vida: {self.vida}")
        print(f"  Personalidad: {self.personalidad.name} ({self.personalidad.descripcion})")
        print(f"  Rol: {self.rol.name} ({self.rol.descripcion})")
        print(f"  Bonus de daño: {self.bonus_de_daño:.0%}")
        print(f"  Bonus de curación: {self.bonus_de_curacion:.0%}")
        print(f"  Escapar: {self.personalidad.probabilidad_de_escapar:.0%}")
        print(f"  Dinero: {self.dinero}")
        print(f"  Objetos: {len(self.inventario)}")


def elegir(titulo, opciones):
    """Muestra una lista numerada y devuelve la opción que eligió el jugador."""
    print(f"\n{titulo}")
    for numero, opcion in enumerate(opciones, start=1):
        print(f"{numero}. {opcion.name} - {opcion.descripcion}")

    while True:
        respuesta = input("Ingresa el número: ").strip()
        if respuesta.isdigit() and 1 <= int(respuesta) <= len(opciones):
            return opciones[int(respuesta) - 1]
        print("Opción inválida. Intenta de nuevo.")


def crear_personaje():
    nombre = input("¿Cómo se llama tu personaje? ").strip() or "Sobreviviente"
    personalidad = elegir("Elige una personalidad:", PERSONALIDADES)
    rol = elegir("Elige un rol:", ROLES)
    return Personaje(nombre, personalidad, rol)
