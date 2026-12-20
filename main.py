# 1. VARIABLES DEL JUEGO
monedas = 0
huevos_mercado = 0
ataque: Sprite = None
ataque_activo = False
enemigos_creados = 0
enemigos_derrotados = 0
madera = 0
puerta_abierta = False
patatas = 0
huevos = 0
nivel = 1
granja_completada = False
pollos = 0
cabras = 0
caballos = 0
mercado_completado = False
direccion = "abajo"
granjero: Sprite = None

# 2. TIPOS PERSONALIZADOS DE SPRITES
kindEnemigo = SpriteKind.create()
kindMadera = SpriteKind.create()
kindAtaque = SpriteKind.create()
kindPuerta = SpriteKind.create()
kindPatata = SpriteKind.create()
kindHuevo = SpriteKind.create()
kindMercado = SpriteKind.create()
kindDecoracion = SpriteKind.create()

# 3. ESCENARIOS DECORATIVOS
def limpiar_decoracion():
    for decoracion in sprites.all_of_kind(kindDecoracion):
        decoracion.destroy()


def crear_arbol(x, y):
    arbol = sprites.create(img("""
        . . . . 2 2 2 2 . . . .
        . . 2 2 2 2 2 2 2 2 . .
        . 2 2 2 2 2 2 2 2 2 2 .
        . . . . 5 5 5 5 . . . .
        . . . . 5 5 5 5 . . . .
        . . . . 5 5 5 5 . . . .
    """), kindDecoracion)
    arbol.set_position(x, y)


def crear_flores(x, y):
    flores = sprites.create(img("""
        . . . 5 . . . 5 . . . .
        . . 5 5 5 . 5 5 5 . . .
        . . . 5 . . . 5 . . . .
        . . . . 4 4 4 . . . . .
        . . . 4 4 4 4 4 . . . .
    """), kindDecoracion)
    flores.set_position(x, y)


def crear_escenario_bosque():
    limpiar_decoracion()

    crear_flores(15, 20)
    crear_flores(145, 20)
    crear_flores(15, 105)
    crear_flores(145, 105)


def crear_escenario_granja():
    limpiar_decoracion()
    crear_flores(15, 20)
    crear_flores(145, 20)
    crear_flores(15, 105)
    crear_flores(145, 105)


def crear_escenario_mercado():
    limpiar_decoracion()
    crear_flores(12, 105)
    crear_flores(148, 105)

# 4. CREAR AL JUGADOR
granjero = sprites.create(img("""
        . . . . 5 5 5 5 . . . .
        . . . 5 5 5 5 5 5 . . .
        . . . . 5 5 5 5 . . . .
        . . . . 2 2 2 2 . . . .
        . . . 2 2 2 2 2 2 . . .
        . . . . 2 2 2 2 . . . .
        . . . . 2 2 2 2 . . . .
        . . . 2 2 . . 2 2 . . .
        . . . 2 2 . . 2 2 . . .
        . . . 2 2 . . 2 2 . . .
        . . . . . . . . . . . .
        """),
    SpriteKind.player)

granjero.set_position(80, 100)
controller.move_sprite(granjero, 100, 100)
granjero.set_stay_in_screen(True)

scene.set_background_image(assets.image("""
    forest2
"""))
crear_escenario_bosque()

info.set_life(3)
info.set_score(0)

# 5. DIRECCION DEL JUGADOR

def on_up_pressed():
    global direccion
    direccion = "arriba"
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)


def on_down_pressed():
    global direccion
    direccion = "abajo"
controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed)


def on_left_pressed():
    global direccion
    direccion = "izquierda"
controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed)


def on_right_pressed():
    global direccion
    direccion = "derecha"
controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed)

# 6. NIVEL 1: EL BOSQUE
game.splash("EL CONVERSOR RURAL", "La aventura del granjero")
game.splash("NIVEL 1: EL BOSQUE",
    "Derrota a los enemigos y recoge madera")

# CREAR MADERA
def crear_madera():
    tronco = sprites.create(img("""
        . . . . 6 6 6 6 . . . .
        . . 6 6 4 4 4 4 6 6 . .
        . 6 6 4 4 4 4 4 4 6 6 .
        6 6 4 4 4 4 4 4 4 4 6 6
        6 6 4 4 4 4 4 4 4 4 6 6
        . 6 6 4 4 4 4 4 4 6 6 . .
        . . 6 6 6 6 6 6 6 6 . .
        . . . . 6 6 6 6 . . . .
    """), kindMadera)

    posicion_valida = False

    while not posicion_valida:
        x = randint(15, 145)
        y = randint(15, 105)
        posicion_valida = True

        for otro_tronco in sprites.all_of_kind(kindMadera):
            if abs(x - otro_tronco.x) < 15 and abs(y - otro_tronco.y) < 15:
                posicion_valida = False

    tronco.set_position(x, y)


for index in range(15):
    crear_madera()



# CREAR ENEMIGOS
def on_update_interval():
    global enemigos_creados
    if nivel == 1 and enemigos_creados < 5:
        enemigo = sprites.create(img("""
            . . . . 2 2 2 2 . . . .
            . . . 2 2 2 2 2 2 . . .
            . . 2 2 1 2 2 1 2 2 . .
            . . 2 2 2 2 2 2 2 2 . .
            . . . 2 2 2 2 2 2 . . .
            . . 2 . . 2 2 . . 2 . .
            . 2 . . . . . . . . 2 .
            . . . . . . . . . . . .
        """), kindEnemigo)
        enemigo.set_position(randint(10, 150), randint(10, 110))
        enemigo.follow(granjero, 25)
        enemigos_creados += 1

game.on_update_interval(2500, on_update_interval)

# 7. ABRIR LA PUERTA
def abrir_puerta():
    global puerta_abierta
    if not puerta_abierta:
        puerta_abierta = True
        puerta = sprites.create(img("""
                . . 5 5 5 5 5 5 . .
                . . 5 5 5 5 5 5 . .
                . . 5 5 . . 5 5 . .
                . . 5 5 . . 5 5 . .
                . . 5 5 . . 5 5 . .
                . . 5 5 . . 5 5 . .
                . . 5 5 5 5 5 5 . .
                . . 5 5 5 5 5 5 . .
                """),
            kindPuerta)
        puerta.set_position(145, 15)
        game.splash("PUERTA DESBLOQUEADA", "Encuentra la salida")

# 8. RECIBIR DAÑO
def on_on_overlap(jugador, enemigo2):
    global enemigos_derrotados
    enemigo2.destroy()
    enemigos_derrotados += 1
    info.change_life_by(-1)
    scene.camera_shake(4, 200)
    if enemigos_derrotados >= 5:
        abrir_puerta()

sprites.on_overlap(SpriteKind.player, kindEnemigo, on_on_overlap)

# 9. RECOGER MADERA
def on_on_overlap2(jugador2, tronco2):
    global madera
    tronco2.destroy()
    madera += 1
    info.change_score_by(5)
    game.show_long_text("Madera recogida: " + str(madera),
        DialogLayout.BOTTOM)

sprites.on_overlap(SpriteKind.player, kindMadera, on_on_overlap2)

# 10. PASAR AL NIVEL 2
def on_on_overlap3(jugador3, puerta2):
    if puerta_abierta and nivel == 1:
        puerta2.destroy()
        game.splash("NIVEL 1 COMPLETADO",
            "Madera conseguida: " + str(madera))
        iniciar_nivel2()

sprites.on_overlap(SpriteKind.player, kindPuerta, on_on_overlap3)

# 11. NIVEL 2: LA GRANJA
# CREAR PATATAS
def crear_patata(x: number, y: number):
    nueva_patata = sprites.create(img("""
            . . . . . . 4 4 4 . . . . . . .
            . . . 4 4 4 4 4 4 4 4 . . . . .
            . . 4 4 4 4 4 4 4 4 4 4 . . . .
            . 4 4 4 4 4 4 4 4 4 4 4 4 . . .
            4 4 4 4 4 4 4 4 4 4 4 4 4 4 . .
            4 4 4 4 4 4 4 4 4 4 4 4 4 4 . .
            . 4 4 4 4 4 4 4 4 4 4 4 4 . . .
            . . 4 4 4 4 4 4 4 4 4 4 . . . .
            . . . 4 4 4 4 4 4 4 4 . . . . .
            . . . . 4 4 4 4 4 4 . . . . . .
            """),
        kindPatata)
    nueva_patata.set_position(x, y)


# CREAR HUEVOS
def crear_huevo(x2: number, y2: number):
    nuevo_huevo = sprites.create(img("""
            . . . . . . 1 5 1 5 . . . . . . .
            . . . . . 1 5 1 1 1 5 . . . . . .
            . . . . 1 5 1 1 1 1 1 5 . . . . .
            . . . 1 5 1 1 1 1 1 1 1 5 . . . .
            . . . 1 5 1 1 1 1 1 1 1 5 . . . .
            . . . 1 5 1 1 1 1 1 1 1 5 . . . .
            . . . . 1 5 1 1 1 1 1 5 . . . . .
            . . . . . 1 5 1 1 1 5 . . . . . .
            . . . . . . 1 5 1 5 . . . . . . .
            """),
        kindHuevo)
    nuevo_huevo.set_position(x2, y2)


# INICIAR NIVEL 2
def iniciar_nivel2():
    global nivel
    nivel = 2
    scene.set_background_image(assets.image("""
        forest1
    """))
    crear_escenario_granja()
    granjero.set_position(80, 100)
    game.splash("NIVEL 2: LA GRANJA",
        "Recoge 3 patatas y 3 huevos")
    crear_patata(35, 35)
    crear_patata(80, 55)
    crear_patata(130, 35)
    crear_huevo(35, 100)
    crear_huevo(80, 115)
    crear_huevo(130, 100)


# RECOGER PATATAS
def on_on_overlap4(jugador4, objeto):
    global patatas
    objeto.destroy()
    patatas += 1
    info.change_score_by(5)
    if patatas == 3:
        game.splash("PATATAS COMPLETADAS",
            "Has recogido 3 patatas")
    comprobar_granja()

sprites.on_overlap(SpriteKind.player, kindPatata, on_on_overlap4)


# RECOGER HUEVOS
def on_on_overlap5(jugador5, objeto2):
    global huevos
    objeto2.destroy()
    huevos += 1
    info.change_score_by(5)
    if huevos == 3:
        game.splash("HUEVOS COMPLETADOS",
            "Has recogido 3 huevos")
    comprobar_granja()

sprites.on_overlap(SpriteKind.player, kindHuevo, on_on_overlap5)


# COMPROBAR OBJETIVOS
def comprobar_granja():
    global granja_completada
    if patatas == 3 and huevos == 3 and not granja_completada:
        granja_completada = True
        game.splash("GRANJA COMPLETADA",
            "Has conseguido todos los productos")
        iniciar_nivel3()

# 12. NIVEL 3: EL MERCADO
# CREAR PUESTOS
def crear_puesto(x3: number, y3: number):
    nuevo_puesto = sprites.create(img("""
        . . . 2 2 2 2 2 2 . . .
        . . 2 2 2 2 2 2 2 2 . .
        . . 2 2 2 2 2 2 2 2 . .
        . . . 5 5 5 5 5 5 . . .
        . . . 5 5 5 5 5 5 . . .
        . . . 5 . . . . 5 . . .
        . . . 5 . . . . 5 . . .
    """), kindMercado)
    nuevo_puesto.set_position(x3, y3)


# INICIAR NIVEL 3
def iniciar_nivel3():
    global nivel
    nivel = 3
    scene.set_background_image(assets.image("""
        cityscape
    """))
    crear_escenario_mercado()
    granjero.set_position(80, 105)
    game.splash("NIVEL 3: EL MERCADO",
        "Bienvenido al mercado rural")
    game.splash("OBJETIVO",
        "Compra 1 pollo, 1 cabra y 1 caballo")
    game.splash("INTERCAMBIOS",
        "3 patatas o 3 huevos = 6 monedas")
    crear_puesto(35, 40)
    crear_puesto(80, 40)
    crear_puesto(125, 40)


# 13. MOSTRAR INVENTARIO

def mostrar_inventario():

    game.splash("INVENTARIO",
        "Madera: " + str(madera) +
        " | Monedas: " + str(monedas))

    game.splash("ANIMALES",
        "Pollos: " + str(pollos) +
        " Cabras: " + str(cabras) +
        " Caballos: " + str(caballos))

    game.splash("PRODUCTOS",
        "Patatas: " + str(patatas) +
        " | Huevos: " + str(huevos))


# 14. COMPRAR ANIMALES

def comprar_pollo():
    global madera, pollos

    if pollos >= 1:
        game.splash("YA TIENES UN POLLO")
    elif madera >= 3:
        madera -= 3
        pollos += 1
        info.change_score_by(10)

        game.splash("COMPRA REALIZADA",
            "Has comprado 1 pollo")
        mostrar_inventario()
        comprobar_final()
    else:
        game.splash("MADERA INSUFICIENTE",
            "Necesitas 3 maderas")


def comprar_cabra():
    global madera, cabras

    if cabras >= 1:
        game.splash("YA TIENES UNA CABRA")
    elif madera >= 4:
        madera -= 4
        cabras += 1
        info.change_score_by(10)

        game.splash("COMPRA REALIZADA",
            "Has comprado 1 cabra")
        mostrar_inventario()
        comprobar_final()
    else:
        game.splash("MADERA INSUFICIENTE",
            "Necesitas 4 maderas")


def comprar_caballo():
    global madera, caballos

    if caballos >= 1:
        game.splash("YA TIENES UN CABALLO")
    elif madera >= 8:
        madera -= 8
        caballos += 1
        info.change_score_by(10)

        game.splash("COMPRA REALIZADA",
            "Has comprado 1 caballo")
        mostrar_inventario()
        comprobar_final()
    else:
        game.splash("MADERA INSUFICIENTE",
            "Necesitas 8 maderas")


# COMPROBAR FINAL DEL JUEGO

def comprobar_final():
    global mercado_completado

    if pollos >= 1 and cabras >= 1 and caballos >= 1 and not mercado_completado:

        mercado_completado = True

        game.splash("¡FELICIDADES!",
            "¡HAS COMPLETADO EL CONVERSOR RURAL!")

        game.splash("TU GRANJA",
            "1 pollo, 1 cabra y 1 caballo")

        game.splash("MONEDAS CONSEGUIDAS",
            str(monedas) + " monedas")

        game.over(True)


# 15. INTERCAMBIAR PRODUCTOS POR MONEDAS

def intercambiar_patatas():
    global patatas, monedas

    if patatas >= 3:
        patatas -= 3
        monedas += 6

        game.splash("INTERCAMBIO REALIZADO",
            "3 patatas = 6 monedas")

        mostrar_inventario()

    else:
        game.splash("PRODUCTOS INSUFICIENTES",
            "Necesitas 3 patatas")


def intercambiar_huevos():
    global huevos, monedas

    if huevos >= 3:
        huevos -= 3
        monedas += 6

        game.splash("INTERCAMBIO REALIZADO",
            "3 huevos = 6 monedas")

        mostrar_inventario()

    else:
        game.splash("PRODUCTOS INSUFICIENTES",
            "Necesitas 3 huevos")

# 16. INTERACTUAR CON LOS PUESTOS

def abrir_menu_mercado():

    # PUESTO DE ANIMALES
    if abs(granjero.x - 35) < 30 and abs(granjero.y - 40) < 30:

        opcion = game.ask_for_number(
            "1=Pollo 2=Cabra 3=Caballo", 1)

        if opcion == 1:
            comprar_pollo()

        elif opcion == 2:
            comprar_cabra()

        elif opcion == 3:
            comprar_caballo()

        else:
            game.splash("OPCION NO VALIDA")

    # PUESTO DE PATATAS
    elif abs(granjero.x - 80) < 30 and abs(granjero.y - 40) < 30:
        intercambiar_patatas()

    # PUESTO DE HUEVOS
    elif abs(granjero.x - 125) < 30 and abs(granjero.y - 40) < 30:
        intercambiar_huevos()

    else:
        game.splash("MERCADO RURAL",
                    "Acercate a un puesto")


# 17. BOTON A: ATACAR O INTERACTUAR

def on_a_pressed():
    global ataque, enemigos_derrotados, ataque_activo

    if ataque_activo:
        return

    ataque_activo = True

    if nivel == 3:
        abrir_menu_mercado()

    else:
        ataque = sprites.create(img("""
            . . 2 2 2 2 . .
            2 2 2 2 2 2 2 2
            . . 2 2 2 2 . .
        """), kindAtaque)

        if direccion == "derecha":
            ataque.set_position(granjero.x + 18, granjero.y)
        elif direccion == "izquierda":
            ataque.set_position(granjero.x - 18, granjero.y)
        elif direccion == "arriba":
            ataque.set_position(granjero.x, granjero.y - 18)
        else:
            ataque.set_position(granjero.x, granjero.y + 18)

        for enemigo3 in sprites.all_of_kind(kindEnemigo):
            if abs(ataque.x - enemigo3.x) < 28 and abs(ataque.y - enemigo3.y) < 28:
                enemigo3.destroy()
                enemigos_derrotados += 1
                info.change_score_by(10)

                if enemigos_derrotados >= 5:
                    abrir_puerta()

        pause(150)
        ataque.destroy()
        ataque = None


def on_a_released():
    global ataque_activo
    ataque_activo = False


controller.A.on_event(
    ControllerButtonEvent.PRESSED,
    on_a_pressed
)

controller.A.on_event(
    ControllerButtonEvent.RELEASED,
    on_a_released
)

# 18. BOTON B: MOSTRAR INVENTARIO
def on_b_pressed():
    mostrar_inventario()

controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)