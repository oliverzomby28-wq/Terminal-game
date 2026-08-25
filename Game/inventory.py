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