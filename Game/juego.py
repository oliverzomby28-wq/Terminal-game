from main import mostrar_menu, main
from inventory import Item, Inventario, CATALOGO

class TestGame:
    def test_item_creation(self):
        item = Item("Pistola", 100, 40, bullets=20, damage=15)
        assert item.name == "Pistola"
        assert item.price == 100
        assert item.sale == 40
        assert item.bullets == 20
        assert item.damage == 15
        assert item.healing == 0

    def test_inventario_add_and_search(self):
        inventario = Inventario()
        pistola = CATALOGO["pistola"]()
        inventario.agregar(pistola)
        found_item = inventario.buscar("pistola")
        assert found_item is not None
        assert found_item.name == "Pistola"

    def test_main_function_runs(self):
        # This test checks if the main function can be called without errors.
        # Note: This will not test user input or output.
        try:
            main()
        except Exception as e:
            assert False, f"main() raised an exception: {e}"