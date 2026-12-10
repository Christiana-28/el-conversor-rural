# Mercado de intercambio de productos rurales

def mostrar_menu_principal():
    game.splash("EL CONVERSOR RURAL", "Mercado de intercambio")

    game.splash("¡Bienvenido/a!", "Intercambia lena por productos rurales")

    opcion = game.ask_for_number(
        "1 Gallina 2 Patatas 3 Cabra 4 Huevos 5 Caballo 0 Salir",
        1,
        True
    )

    return opcion


# Programa principal
while True:

    opcion = mostrar_menu_principal()

    if opcion == 0:
        game.splash("¡Hasta pronto!", "Gracias por visitar el mercado")
        break

    elif opcion == 1:
        game.splash("Gallina", "Has seleccionado gallinas")

    elif opcion == 2:
        game.splash("Patatas", "Has seleccionado patatas")

    elif opcion == 3:
        game.splash("Cabra", "Has seleccionado cabras")

    elif opcion == 4:
        game.splash("Huevos", "Has seleccionado huevos")

    elif opcion == 5:
        game.splash("Caballo", "Has seleccionado caballos")

    else:
        game.splash("Error", "Selecciona una opcion valida")


