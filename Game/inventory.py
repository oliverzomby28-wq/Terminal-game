"""Objetos del juego, el catálogo de la tienda y la mochila del jugador."""


class Item:
    def __init__(self, name, price, sale, bullets=0, damage=0, healing=0):
        self.name = name
        self.price = price
        self.sale = sale
        self.bullets = bullets
        self.damage = damage
        self.healing = healing

    def mostrar(self):
        print(f"\n{self.name}")
        if self.damage:  print(f"  Daño: {self.damage}")
        if self.bullets: print(f"  Balas: {self.bullets}")
        if self.healing: print(f"  Curación: {self.healing}")
        print(f"  Precio: {self.price} | Venta: {self.sale}")


def Pistol():      return Item("Pistola", 100, 40, bullets=20, damage=15)
def rifle():       return Item("Rifle", 200, 80, bullets=30, damage=25)
def shotgun():     return Item("Escopeta", 150, 60, bullets=10, damage=30)
def knife():       return Item("Cuchillo", 50, 20, damage=10)
def shovel():      return Item("Pala", 30, 10, damage=5)
def kit():         return Item("Botiquín", 50, 20, healing=50)
def bandage():     return Item("Vendas", 20, 5, healing=20)
def light_ammo():  return Item("Munición", 30, 10, bullets=10)
def heavy_ammo():  return Item("Munición pesada", 50, 20, bullets=5)


# El catálogo guarda las funciones, no los objetos: así cada compra crea
# un objeto nuevo y dos jugadores nunca comparten la misma pistola.
CATALOGO = {
    "pistola": Pistol,
    "rifle": rifle,
    "escopeta": shotgun,
    "cuchillo": knife,
    "pala": shovel,
    "botiquín": kit,
    "vendas": bandage,
    "munición": light_ammo,
    "munición pesada": heavy_ammo,
}


class Inventario:
    """La mochila del jugador."""

    def __init__(self):
        self.objetos = []

    def agregar(self, objeto):
        self.objetos.append(objeto)

    def buscar(self, nombre):
        """Busca sin distinguir mayúsculas. Devuelve el objeto o None."""
        clave = nombre.strip().lower()
        for objeto in self.objetos:
            if objeto.name.lower() == clave:
                return objeto
        return None

    def quitar(self, nombre):
        """Saca el objeto del inventario y lo devuelve, o None si no estaba."""
        objeto = self.buscar(nombre)
        if objeto is not None:
            self.objetos.remove(objeto)
        return objeto

    def valor_total(self):
        """Cuánto darían por todo lo que llevas encima."""
        return sum(objeto.sale for objeto in self.objetos)

    def mostrar(self):
        if not self.objetos:
            print("\nTu inventario está vacío.")
            return

        print("\n--- Inventario ---")
        for objeto in self.objetos:
            objeto.mostrar()
        print(f"\nValor de venta total: {self.valor_total()} monedas.")

    def __len__(self):
        return len(self.objetos)
