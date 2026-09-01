"""Dinero del jugador y la tienda donde se compra y se vende."""


class Dinero:
    """Guarda cuánto dinero tiene el jugador y controla que nunca baje de 0."""

    def __init__(self, cantidad=0):
        if cantidad < 0:
            raise ValueError("No puedes empezar con dinero negativo.")
        self.cantidad = cantidad

    def agregar_dinero(self, cantidad):
        if cantidad < 0:
            raise ValueError("Para restar dinero usa quitar_dinero().")
        self.cantidad += cantidad

    def puede_pagar(self, cantidad):
        return self.cantidad >= cantidad

    def quitar_dinero(self, cantidad):
        """Devuelve True si se pudo pagar, False si no alcanzaba."""
        if cantidad < 0:
            raise ValueError("Para sumar dinero usa agregar_dinero().")
        if not self.puede_pagar(cantidad):
            return False
        self.cantidad -= cantidad
        return True

    def mostrar_dinero(self):
        print(f"Tienes {self.cantidad} monedas de oro.")

    def __str__(self):
        return f"{self.cantidad} monedas de oro"


class Tienda:
    """Conecta el dinero con el inventario: comprar resta, vender suma.

    Recibe el catálogo (nombre -> función que crea el objeto) para no
    depender de una lista fija escrita aquí dentro.
    """

    def __init__(self, catalogo):
        self.catalogo = catalogo

    def mostrar_catalogo(self):
        print("\n--- Tienda ---")
        for objeto_nuevo in self.catalogo.values():
            objeto_nuevo().mostrar()

    def comprar(self, nombre, dinero, inventario):
        """Devuelve (exito, mensaje) para que quien llama decida qué imprimir."""
        clave = nombre.strip().lower()
        if clave not in self.catalogo:
            return False, f"En la tienda no se vende '{nombre}'."

        objeto = self.catalogo[clave]()
        if not dinero.quitar_dinero(objeto.price):
            faltante = objeto.price - dinero.cantidad
            return False, f"Te faltan {faltante} monedas para {objeto.name}."

        inventario.agregar(objeto)
        return True, f"Compraste {objeto.name} por {objeto.price} monedas."

    def vender(self, nombre, dinero, inventario):
        objeto = inventario.quitar(nombre)
        if objeto is None:
            return False, f"No tienes '{nombre}' en tu inventario."

        dinero.agregar_dinero(objeto.sale)
        return True, f"Vendiste {objeto.name} por {objeto.sale} monedas."
