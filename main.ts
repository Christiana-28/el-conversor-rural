//  1. VARIABLES DEL JUEGO
let ataque : Sprite = null
let ataque_activo = false
let enemigos_creados = 0
let enemigos_derrotados = 0
let madera = 0
let puerta_abierta = false
let patatas = 0
let huevos = 0
let patatas_kg = 0
let nivel = 1
let granja_completada = false
let pollos = 0
let cabras = 0
let caballos = 0
let mercado_completado = false
let direccion = "abajo"
let granjero : Sprite = null
ataque = null
//  2. TIPOS PERSONALIZADOS DE SPRITES
let kindEnemigo = SpriteKind.create()
let kindMadera = SpriteKind.create()
let kindAtaque = SpriteKind.create()
let kindPuerta = SpriteKind.create()
let kindPatata = SpriteKind.create()
let kindHuevo = SpriteKind.create()
let kindMercado = SpriteKind.create()
let kindDecoracion = SpriteKind.create()
//  3. ESCENARIOS DECORATIVOS
function limpiar_decoracion() {
    for (let decoracion of sprites.allOfKind(kindDecoracion)) {
        decoracion.destroy()
    }
}

function crear_arbol(x: number, y: number) {
    let arbol = sprites.create(img`
        . . . . 2 2 2 2 . . . .
        . . 2 2 2 2 2 2 2 2 . .
        . 2 2 2 2 2 2 2 2 2 2 .
        . . . . 5 5 5 5 . . . .
        . . . . 5 5 5 5 . . . .
        . . . . 5 5 5 5 . . . .
    `, kindDecoracion)
    arbol.setPosition(x, y)
}

function crear_flores(x: number, y: number) {
    let flores = sprites.create(img`
        . . . 5 . . . 5 . . . .
        . . 5 5 5 . 5 5 5 . . .
        . . . 5 . . . 5 . . . .
        . . . . 4 4 4 . . . . .
        . . . 4 4 4 4 4 . . . .
    `, kindDecoracion)
    flores.setPosition(x, y)
}

function crear_escenario_bosque() {
    limpiar_decoracion()
    crear_flores(15, 20)
    crear_flores(145, 20)
    crear_flores(15, 105)
    crear_flores(145, 105)
}

function crear_escenario_granja() {
    limpiar_decoracion()
    crear_flores(15, 20)
    crear_flores(145, 20)
    crear_flores(15, 105)
    crear_flores(145, 105)
}

function crear_escenario_mercado() {
    limpiar_decoracion()
    crear_flores(12, 105)
    crear_flores(148, 105)
}

//  4. CREAR AL JUGADOR
granjero = sprites.create(img`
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
        `, SpriteKind.Player)
granjero.setPosition(80, 100)
controller.moveSprite(granjero, 100, 100)
granjero.setStayInScreen(true)
scene.setBackgroundImage(assets.image`
    forest2
`)
crear_escenario_bosque()
info.setLife(3)
info.setScore(0)
//  5. DIRECCION DEL JUGADOR
controller.up.onEvent(ControllerButtonEvent.Pressed, function on_up_pressed() {
    
    direccion = "arriba"
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function on_down_pressed() {
    
    direccion = "abajo"
})
controller.left.onEvent(ControllerButtonEvent.Pressed, function on_left_pressed() {
    
    direccion = "izquierda"
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function on_right_pressed() {
    
    direccion = "derecha"
})
//  6. NIVEL 1: EL BOSQUE
game.splash("EL CONVERSOR RURAL", "La aventura del granjero")
game.splash("NIVEL 1: EL BOSQUE", "Derrota a los enemigos y recoge madera")
//  CREAR MADERA
function crear_madera() {
    let tronco = sprites.create(img`
        . . . . 6 6 6 6 . . . .
        . . 6 6 4 4 4 4 6 6 . .
        . 6 6 4 4 4 4 4 4 6 6 .
        6 6 4 4 4 4 4 4 4 4 6 6
        6 6 4 4 4 4 4 4 4 4 6 6
        . 6 6 4 4 4 4 4 4 6 6 . .
        . . 6 6 6 6 6 6 6 6 . .
        . . . . 6 6 6 6 . . . .
    `, kindMadera)
    tronco.setPosition(randint(10, 150), randint(10, 110))
}

for (let index = 0; index < 15; index++) {
    crear_madera()
}
//  CREAR ENEMIGOS
game.onUpdateInterval(2500, function on_update_interval() {
    let enemigo: Sprite;
    
    if (nivel == 1 && enemigos_creados < 5) {
        enemigo = sprites.create(img`
            . . . . 2 2 2 2 . . . .
            . . . 2 2 2 2 2 2 . . .
            . . 2 2 1 2 2 1 2 2 . .
            . . 2 2 2 2 2 2 2 2 . .
            . . . 2 2 2 2 2 2 . . .
            . . 2 . . 2 2 . . 2 . .
            . 2 . . . . . . . . 2 .
            . . . . . . . . . . . .
        `, kindEnemigo)
        enemigo.setPosition(randint(10, 150), randint(10, 110))
        enemigo.follow(granjero, 25)
        enemigos_creados += 1
    }
    
})
//  7. ABRIR LA PUERTA
function abrir_puerta() {
    let puerta: Sprite;
    
    if (!puerta_abierta) {
        puerta_abierta = true
        puerta = sprites.create(img`
                . . 5 5 5 5 5 5 . .
                . . 5 5 5 5 5 5 . .
                . . 5 5 . . 5 5 . .
                . . 5 5 . . 5 5 . .
                . . 5 5 . . 5 5 . .
                . . 5 5 . . 5 5 . .
                . . 5 5 5 5 5 5 . .
                . . 5 5 5 5 5 5 . .
                `, kindPuerta)
        puerta.setPosition(145, 15)
        game.splash("PUERTA DESBLOQUEADA", "Encuentra la salida")
    }
    
}

//  8. RECIBIR DAÑO
sprites.onOverlap(SpriteKind.Player, kindEnemigo, function on_on_overlap(jugador: Sprite, enemigo2: Sprite) {
    
    enemigo2.destroy()
    enemigos_derrotados += 1
    info.changeLifeBy(-1)
    scene.cameraShake(4, 200)
    if (enemigos_derrotados >= 5) {
        abrir_puerta()
    }
    
})
//  9. RECOGER MADERA
sprites.onOverlap(SpriteKind.Player, kindMadera, function on_on_overlap2(jugador2: Sprite, tronco2: Sprite) {
    
    tronco2.destroy()
    madera += 1
    info.changeScoreBy(5)
    game.showLongText("Madera recogida: " + ("" + madera), DialogLayout.Bottom)
})
//  10. PASAR AL NIVEL 2
sprites.onOverlap(SpriteKind.Player, kindPuerta, function on_on_overlap3(jugador3: Sprite, puerta2: Sprite) {
    if (puerta_abierta && nivel == 1) {
        puerta2.destroy()
        game.splash("NIVEL 1 COMPLETADO", "Madera conseguida: " + ("" + madera))
        iniciar_nivel2()
    }
    
})
//  11. NIVEL 2: LA GRANJA
//  CREAR PATATAS
function crear_patata(x: number, y: number) {
    let nueva_patata = sprites.create(img`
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
            `, kindPatata)
    nueva_patata.setPosition(x, y)
}

//  CREAR HUEVOS
function crear_huevo(x2: number, y2: number) {
    let nuevo_huevo = sprites.create(img`
            . . . . . . 1 5 1 5 . . . . . . .
            . . . . . 1 5 1 1 1 5 . . . . . .
            . . . . 1 5 1 1 1 1 1 5 . . . . .
            . . . 1 5 1 1 1 1 1 1 1 5 . . . .
            . . . 1 5 1 1 1 1 1 1 1 5 . . . .
            . . . 1 5 1 1 1 1 1 1 1 5 . . . .
            . . . . 1 5 1 1 1 1 1 5 . . . . .
            . . . . . 1 5 1 1 1 5 . . . . . .
            . . . . . . 1 5 1 5 . . . . . . .
            `, kindHuevo)
    nuevo_huevo.setPosition(x2, y2)
}

//  INICIAR NIVEL 2
function iniciar_nivel2() {
    
    nivel = 2
    scene.setBackgroundImage(assets.image`
        forest1
    `)
    crear_escenario_granja()
    granjero.setPosition(80, 100)
    game.splash("NIVEL 2: LA GRANJA", "Recoge 3 patatas y 3 huevos")
    crear_patata(35, 35)
    crear_patata(80, 55)
    crear_patata(130, 35)
    crear_huevo(35, 100)
    crear_huevo(80, 115)
    crear_huevo(130, 100)
}

//  RECOGER PATATAS
sprites.onOverlap(SpriteKind.Player, kindPatata, function on_on_overlap4(jugador4: Sprite, objeto: Sprite) {
    
    objeto.destroy()
    patatas += 1
    info.changeScoreBy(5)
    if (patatas == 3) {
        game.splash("PATATAS COMPLETADAS", "Has recogido 3 patatas")
    }
    
    comprobar_granja()
})
//  RECOGER HUEVOS
sprites.onOverlap(SpriteKind.Player, kindHuevo, function on_on_overlap5(jugador5: Sprite, objeto2: Sprite) {
    
    objeto2.destroy()
    huevos += 1
    info.changeScoreBy(5)
    if (huevos == 3) {
        game.splash("HUEVOS COMPLETADOS", "Has recogido 3 huevos")
    }
    
    comprobar_granja()
})
//  COMPROBAR OBJETIVOS
function comprobar_granja() {
    
    if (patatas == 3 && huevos == 3 && !granja_completada) {
        granja_completada = true
        game.splash("GRANJA COMPLETADA", "Has conseguido todos los productos")
        iniciar_nivel3()
    }
    
}

//  12. NIVEL 3: EL MERCADO
//  CREAR PUESTOS
function crear_puesto(x3: number, y3: number) {
    let nuevo_puesto = sprites.create(img`
        . . . 2 2 2 2 2 2 . . .
        . . 2 2 2 2 2 2 2 2 . .
        . . 2 2 2 2 2 2 2 2 . .
        . . . 5 5 5 5 5 5 . . .
        . . . 5 5 5 5 5 5 . . .
        . . . 5 . . . . 5 . . .
        . . . 5 . . . . 5 . . .
    `, kindMercado)
    nuevo_puesto.setPosition(x3, y3)
}

//  INICIAR NIVEL 3
function iniciar_nivel3() {
    
    nivel = 3
    scene.setBackgroundImage(assets.image`
        cityscape
    `)
    crear_escenario_mercado()
    granjero.setPosition(80, 105)
    game.splash("NIVEL 3: EL MERCADO", "Bienvenido al mercado rural")
    game.splash("OBJETIVO", "Intercambia productos y consigue animales")
    crear_puesto(35, 40)
    crear_puesto(80, 40)
    crear_puesto(125, 40)
}

//  13. MOSTRAR INVENTARIO
function mostrar_inventario() {
    game.splash("INVENTARIO", "Madera: " + ("" + madera) + " kg")
    game.splash("ANIMALES", "Pollos: " + ("" + pollos) + " Cabras: " + ("" + cabras) + " Caballos: " + ("" + caballos))
    game.splash("PRODUCTOS", "Patatas: " + ("" + patatas_kg) + " kg Huevos: " + ("" + huevos))
}

//  14. COMPRAR ANIMALES
function comprar_pollo() {
    
    if (madera >= 3) {
        madera -= 3
        pollos += 1
        info.changeScoreBy(10)
        comprobar_final()
        game.splash("COMPRA REALIZADA", "Has comprado 1 pollo")
        mostrar_inventario()
    } else {
        game.splash("MADERA INSUFICIENTE", "Necesitas 6 kg de madera")
    }
    
}

function comprar_cabra() {
    
    if (madera >= 4) {
        madera -= 4
        cabras += 1
        info.changeScoreBy(10)
        comprobar_final()
        game.splash("COMPRA REALIZADA", "Has comprado 1 cabra")
        mostrar_inventario()
    } else {
        game.splash("MADERA INSUFICIENTE", "Necesitas 5 kg de madera")
    }
    
}

function comprar_caballo() {
    
    if (madera >= 8) {
        madera -= 8
        caballos += 1
        info.changeScoreBy(10)
        comprobar_final()
        game.splash("COMPRA REALIZADA", "Has comprado 1 caballo")
        mostrar_inventario()
    } else {
        game.splash("MADERA INSUFICIENTE", "Necesitas 12 kg de madera")
    }
    
}

function comprobar_final() {
    if (pollos >= 1 && cabras >= 1 && caballos >= 1) {
        game.splash("¡FELICIDADES!", "¡HAS COMPLETADO EL CONVERSOR RURAL!")
        game.splash("TU GRANJA", "1 pollo, 1 cabra y 1 caballo")
        game.over(true)
    }
    
}

//  15. INTERCAMBIAR PRODUCTOS
function intercambiar_patatas() {
    
    if (madera >= 2) {
        madera -= 2
        patatas_kg += 1.5
        game.splash("INTERCAMBIO REALIZADO", "Has conseguido 1.5 kg de patatas")
        mostrar_inventario()
    } else {
        game.splash("MADERA INSUFICIENTE", "Necesitas 2 kg de madera")
    }
    
}

function intercambiar_huevos() {
    
    if (madera >= 3) {
        madera -= 3
        huevos += 12
        game.splash("INTERCAMBIO REALIZADO", "Has conseguido 12 huevos")
        mostrar_inventario()
    } else {
        game.splash("MADERA INSUFICIENTE", "Necesitas 3 kg de madera")
    }
    
}

//  16. INTERACTUAR CON LOS PUESTOS
function abrir_menu_mercado() {
    let opcion: number;
    if (Math.abs(granjero.x - 35) < 25 && Math.abs(granjero.y - 40) < 25) {
        game.splash("PUESTO DE ANIMALES", "1 Pollo, 2 Cabra, 3 Caballo")
        opcion = game.askForNumber("Elige 1, 2 o 3", 1)
        if (opcion == 1) {
            comprar_pollo()
        } else if (opcion == 2) {
            comprar_cabra()
        } else if (opcion == 3) {
            comprar_caballo()
        } else {
            game.splash("OPCION NO VALIDA")
        }
        
    } else if (Math.abs(granjero.x - 80) < 25 && Math.abs(granjero.y - 40) < 25) {
        game.splash("PUESTO DE AGRICULTURA", "2 kg madera = 1.5 kg patatas")
        intercambiar_patatas()
    } else if (Math.abs(granjero.x - 125) < 25 && Math.abs(granjero.y - 40) < 25) {
        game.splash("PUESTO DE PRODUCTOS", "3 kg madera = 12 huevos")
        intercambiar_huevos()
    } else {
        game.splash("MERCADO RURAL", "Acercate a un puesto para comerciar")
    }
    
}

//  17. BOTON A: ATACAR O INTERACTUAR
controller.A.onEvent(ControllerButtonEvent.Pressed, function on_a_pressed() {
    
    if (nivel == 3) {
        abrir_menu_mercado()
    } else if (!ataque_activo) {
        ataque_activo = true
        ataque = sprites.create(img`
            . . 2 2 2 2 . .
            2 2 2 2 2 2 2 2
            . . 2 2 2 2 . .
        `, kindAtaque)
        if (direccion == "derecha") {
            ataque.setPosition(granjero.x + 18, granjero.y)
        } else if (direccion == "izquierda") {
            ataque.setPosition(granjero.x - 18, granjero.y)
        } else if (direccion == "arriba") {
            ataque.setPosition(granjero.x, granjero.y - 18)
        } else {
            ataque.setPosition(granjero.x, granjero.y + 18)
        }
        
        for (let enemigo3 of sprites.allOfKind(kindEnemigo)) {
            if (Math.abs(ataque.x - enemigo3.x) < 28 && Math.abs(ataque.y - enemigo3.y) < 28) {
                enemigo3.destroy()
                enemigos_derrotados += 1
                info.changeScoreBy(10)
                if (enemigos_derrotados >= 5) {
                    abrir_puerta()
                }
                
            }
            
        }
        pause(200)
        ataque.destroy()
        ataque_activo = false
    }
    
})
//  18. BOTON B: MOSTRAR INVENTARIO
controller.B.onEvent(ControllerButtonEvent.Pressed, function on_b_pressed() {
    mostrar_inventario()
})
