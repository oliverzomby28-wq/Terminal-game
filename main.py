# Crear un personaje


nombre = input("Ingresa el nombre de tu personaje: ")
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


print("Escoge tu rol:")
print("1. Médico")
print("2. Militar")
print("3. Bombero")
print("4. Mecánico")

print("Beneficios:")
print("Médico: Las medicinas curan un 50% más.")
print("Militar: Hace un 20% más de daño con armas de fuego.")
print("Bombero: Tiene más vida inicial y resiste mejor.")
print("Mecánico: Repara armas y consigue más munición.")

opcion_rol = input("Elige uno: ")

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


print("Escoge tu origen:")
print("1. México")
print("2. Canadá")
print("3. España")
print("4. Rusia")

opcion = input("Opción tu origen: ")

if opcion == "1":
    origen = "México"

elif opcion == "2":
    origen = "Canadá"

elif opcion == "3":
    origen = "España"

elif opcion == "4":
    origen = "Rusia"

else:
    origen = "Desconocido"

print("Escoge tu inventario:")
print("Solo puedes escoger 3")

items = [
    "Pistola",
    "Botiquín",
    "Munición para armas pequeñas",
    "Vendas",
    "Rifle",
    "Cuchillo cuerpo a cuerpo",
    "Pala",
    "Escopeta",
    "Munición para armas pesadas",
]

inventario = []

opcion = input("Elige: ")

if opcion == "1":
    inventario.append("Pistola")

elif opcion == "2":
    inventario.append("Botiquín")

elif opcion == "3":
    inventario.append("Munición para armas pequeñas")

elif opcion == "4":
    inventario.append("Vendas")

elif opcion == "5":
    inventario.append("Rifle")

elif opcion == "6":
    inventario.append("Cuchillo cuerpo a cuerpo")

elif opcion == "7":
    inventario.append("Pala")

elif opcion == "8":
    inventario.append("Escopeta")

elif opcion == "9":
    inventario.append("Munición para armas pesadas")

else:
    inventario.append("Vacío")

print("Este es tu inventario:")
print(inventario)

# range(start_inclusive, stop_exclusive, step)
for i in range(10):
    print(i)

items = [
    "Pistola",
    "Botiquín",
    "Munición para armas pequeñas",
    "Vendas",
    "Rifle",
    "Cuchillo cuerpo a cuerpo",
    "Pala",
    "Escopeta",
    "Munición para armas pesadas",
]

print("Escoge 3 elementos para tu inventario: ")
# enumerate() devuelve un iterador de tuplas (indice, valor)
for i, item in enumerate(items):
    print(f"{i +  1}. {item}")

# Checar como hacer que te muestre la lista de opciones 3 veces, para seleccionar un objecto. 

# for o while

# for es para iterar elementos que ya sabemos cuantos son
# while es para iterar elementos que no sabemos cuantos son

# En cadenas de caracteres, las comillas simples y dobles son equivalentes
# En las f-strings se puede poner cualquier tipo de expresion
# {i + 1} operaciones aritmeticas
# items[0] elemento de lista


inventario = []

inventario.append({'balas de pistola': 10})

inventario[0]['balas de pistola'] = inventario[0]['balas de pistola'] + 10
# derrotas un zombie que tira balas de pistola
# las tomas

# checar si ya tenes balas en el inventario
for i, item in enumerate(inventario):
    if 'balas' in inventario[i]: # si ya tenes balas
        # sumar las balas que ya tenes con las nuevas
        inventario[i] = inventario[i] + 10
    else:
         inventario.append('balas de pistola')