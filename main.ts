let opcion: number;
//  Mercado de intercambio de productos rurales
function mostrar_menu_principal(): number {
    game.splash("EL CONVERSOR RURAL", "Mercado de intercambio")
    game.splash("¡Bienvenido/a!", "Intercambia lena por productos rurales")
    let opcion = game.askForNumber("1 Gallina 2 Patatas 3 Cabra 4 Huevos 5 Caballo 0 Salir", 1, true)
    return opcion
}

//  Programa principal
while (true) {
    opcion = mostrar_menu_principal()
    if (opcion == 0) {
        game.splash("¡Hasta pronto!", "Gracias por visitar el mercado")
        break
    } else if (opcion == 1) {
        game.splash("Gallina", "Has seleccionado gallinas")
    } else if (opcion == 2) {
        game.splash("Patatas", "Has seleccionado patatas")
    } else if (opcion == 3) {
        game.splash("Cabra", "Has seleccionado cabras")
    } else if (opcion == 4) {
        game.splash("Huevos", "Has seleccionado huevos")
    } else if (opcion == 5) {
        game.splash("Caballo", "Has seleccionado caballos")
    } else {
        game.splash("Error", "Selecciona una opcion valida")
    }
    
}
