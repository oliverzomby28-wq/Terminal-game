import inventario

nombre = input("Ingresa el nombre de tu personaje: ")

print("\nEscoge tu personalidad:")
print("1. Valiente")
print("2. Sigiloso")
print("3. Inteligente")
print("4. Agresivo")

opcion_juego = input("Elige uno: ")

if opcion_juego == "1":
    juego = "Valiente"
    habilidad_juego = "Hace 10 puntos más de daño."

elif opcion_juego == "2":
    juego = "Sigiloso"
    habilidad_juego = "Los zombis tardan más en detectarte."

elif opcion_juego == "3":
    juego = "Inteligente"
    habilidad_juego = "Encuentra más recursos."

elif opcion_juego == "4":
    juego = "Agresivo"
    habilidad_juego = "Hace más daño, pero gasta más munición."

else:
    juego = "Desconocido"
    habilidad_juego = "Sin habilidad."


print("\nEscoge tu rol:")
print("1. Médico")
print("2. Militar")
print("3. Bombero")
print("4. Mecánico")

print("\nBeneficios:")
print("Médico: Las medicinas curan un 50% más.")
print("Militar: Hace un 20% más de daño con armas de fuego.")
print("Bombero: Tiene más vida inicial y resiste mejor.")
print("Mecánico: Repara armas y consigue más munición.")

opcion_rol = input("\nElige uno: ")

if opcion_rol == "1":
    rol = "Médico"
    habilidad_rol = "Las medicinas curan un 50% más."

elif opcion_rol == "2":
    rol = "Militar"
    habilidad_rol = "Hace un 20% más de daño con armas de fuego."

elif opcion_rol == "3":
    rol = "Bombero"
    habilidad_rol = "Tiene más vida inicial y resiste mejor."

elif opcion_rol == "4":
    rol = "Mecánico"
    habilidad_rol = "Repara armas y consigue más munición."

else:
    rol = "Desconocido"
    habilidad_rol = "Sin habilidad."



print("\nEscoge tu origen:")
print("1. México")
print("2. Canadá")
print("3. España")
print("4. Rusia")

opcion_origen = input("Elige uno: ")

if opcion_origen == "1":
    origen = "México"

elif opcion_origen == "2":
    origen = "Canadá"

elif opcion_origen == "3":
    origen = "España"

elif opcion_origen == "4":
    origen = "Rusia"

else:
    origen = "Desconocido"


items = [
    inventario.Pistol(),
    inventario.kit(),
    inventario.light_ammo(),
    inventario.bandage(),
    inventario.rifle(),
    inventario.knife(),
    inventario.shovel(),
    inventario.shotgun(),
    inventario.heavy_ammo()
]


inventario_jugador = []

print("Solo puedes escoger 3 objetos.\n")



while len(inventario_jugador) < 3:

    print("\nObjetos disponibles:")

    for i, item in enumerate(items):
        print(f"{i + 1}. {item.name}")

    opcion = input("\nElige un objeto: ")

    if not opcion.isdigit():
        print("Tienes que escribir un número.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > len(items):
        print("Esa opción no existe.")
        continue

    objeto = items[opcion - 1]

    if objeto in inventario_jugador:
        print("Ya tienes ese objeto. Escoge otro.")
        continue

    inventario_jugador.append(objeto)

    print(f"{objeto.name} añadido al inventario.")

    print(f"Objetos seleccionados: {len(inventario_jugador)}/3")


print("Tu nombre es :", nombre)
print("Tu personalidad es :", juego)
print("Tu habilidad es :", habilidad_juego)
print("Tu rol es :", rol)
print("Habilidad del rol:", habilidad_rol)
print("Tu origen es :", origen)


for Item in inventario_jugador:
    Item.mostrar()
  