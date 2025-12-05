#importar
import pygame as py 
import sys 
import random 

# Inicializar Pygame
py.init()

# Configurar volumen de la música (entre valores de 0.0 a 1.0)
py.mixer.music.set_volume(0.2)

# Canciones
musica_juego = "musica/juego.mp3"
musica_menu = "musica/menu.mp3"
musica_derrota = "musica/derrota.mp3"
musica_victoria = "musica/victoria.mp3"

#dimensiones ventana - juego
VENTANA_ANCHO = 900 
VENTANA_ALTO = 600
#crear la ventana
ventana = py.display.set_mode((VENTANA_ANCHO, VENTANA_ALTO))
py.display.set_caption("Miraflores VS Teja")

#dimensiones botones + pos
ANCHO_BTN_JUGAR = 320
ALTO_BTN_JUGAR = 300 
ANCHO_BTN_INSTRUCCIONES = 42
ALTO_BTN_INSTRUCCIONES = 42
ANCHO_BTN_ATRAS = 100
ALTO_BTN_ATRAS = 50
ALTO_BTN_SIGUENTE = 50
ANCHO_BTN_SIGUENTE = 130
POS_JUGAR = (290, 350) #pos del botón x,y
POS_INSTRUCCIONES = (5, 5) 
POS_ATRAS = (10, 10) 
POS_SIGUENTE = (750,530)

#Tamaño del tablero y celdas
TAMANO_CELDA = 27
TAMANO_TABLERO = 15  #15x15 celdas

#Colores tablero
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
ROJO = (255, 0, 0)

#posiciones iniciales del tablero
POS_TABLERO_JUGADOR = (30, 160) 
POS_TABLERO_CPU = (470, 160)

#tableros vacíos
TABLERO_JUGADOR = []
for i in range(TAMANO_TABLERO):
    b=[]
    for j in range(TAMANO_TABLERO):
        b.append(0)
    TABLERO_JUGADOR.append(b)

TABLERO_CPU = []
for i in range(TAMANO_TABLERO):
    b=[]
    for j in range(TAMANO_TABLERO):
        b.append(0)
    TABLERO_CPU.append(b)

#Posición inicial del cursor del jugador
POS_CURSOR = [0, 0]

#img
BARCO = py.image.load("imagenes/taxi2.png")
BARCO = py.transform.scale(BARCO, (TAMANO_CELDA, TAMANO_CELDA))
BOMBA = py.image.load("Imagenes/bomba.png")
BOMBA = py.transform.scale(BOMBA, (TAMANO_CELDA, TAMANO_CELDA))
NIEBLA = py.image.load("imagenes/niebla.png")
NIEBLA = py.transform.scale(NIEBLA, (TAMANO_CELDA, TAMANO_CELDA))
BARCO_FUEGO = py.image.load("imagenes/barco_quemado.png")
BARCO_FUEGO = py.transform.scale(BARCO_FUEGO, (TAMANO_CELDA, TAMANO_CELDA))
POWER_UP_HORIZONTAL = py.image.load("imagenes/pescado.png")
POWER_UP_HORIZONTAL = py.transform.scale(POWER_UP_HORIZONTAL, (TAMANO_CELDA, TAMANO_CELDA))
POWER_UP_VERTICAL = py.image.load("imagenes/pinguino.png")
POWER_UP_VERTICAL = py.transform.scale(POWER_UP_VERTICAL, (TAMANO_CELDA, TAMANO_CELDA))

# Función para posicionar barcos y power-ups
def posicionar_objetos(tablero):
    barcos = [4, 4, 4, 3, 3, 3, 3, 3, 2, 2, 2, 2]  # tamaños de los barcos
    for barco in barcos:
        colocado = False
        while not colocado:
            orientacion = random.choice(['H', 'V'])  # barcos en horizontal y vertical aleatoriamente
            if orientacion == 'H': 
                fila = random.randint(0, TAMANO_TABLERO - 1)
                col = random.randint(0, TAMANO_TABLERO - barco)
                if all(tablero[fila][c] == 0 for c in range(col, col + barco)):
                    for c in range(col, col + barco):
                        tablero[fila][c] = 1
                    colocado = True
            else:
                fila = random.randint(0, TAMANO_TABLERO - barco)
                col = random.randint(0, TAMANO_TABLERO - 1)
                if all(tablero[f][col] == 0 for f in range(fila, fila + barco)):
                    for f in range(fila, fila + barco):
                        tablero[f][col] = 1
                    colocado = True

    # Añadir un power-up horizontal y uno vertical
    while True:
        fila = random.randint(0, TAMANO_TABLERO - 1)
        col = random.randint(0, TAMANO_TABLERO - 1)
        if tablero[fila][col] == 0:
            tablero[fila][col] = 4  # Power-up horizontal
            break
    while True:
        fila = random.randint(0, TAMANO_TABLERO - 1)
        col = random.randint(0, TAMANO_TABLERO - 1)
        if tablero[fila][col] == 0:
            tablero[fila][col] = 5  # Power-up vertical
            break

# Posicionar barcos y power-ups al inicio del juego
posicionar_objetos(TABLERO_JUGADOR)
posicionar_objetos(TABLERO_CPU)

def boton(imagen_path, tamaño, pos, ventana):
    imagen = py.image.load(imagen_path)
    imagen = py.transform.scale(imagen, tamaño)  #Redimensionar la imagen 
    rectangulo = imagen.get_rect(topleft=pos)
    ventana.blit(imagen, rectangulo)  #imagen en la posición especificada de la ventana
    return rectangulo  #devuelve el rectangulo del botón

def pagina_instrucciones(ventana):
    instrucciones = True #controla si se debe seguir mostrando la pag
    while instrucciones: 
        fondo_in = py.image.load("imagenes/fondo_instrucciones.jpg")
        fondo_in = py.transform.scale(fondo_in, (VENTANA_ANCHO, VENTANA_ALTO)) #img con las dimensiones
        ventana.blit(fondo_in, (0, 0)) #mostrar la img de fondo
        boton_atras = boton("imagenes/boton_volver.png", (ANCHO_BTN_ATRAS, ALTO_BTN_ATRAS), POS_ATRAS, ventana)  # Botón de atrás
        py.display.update() #actualiza

        for event in py.event.get():
            if event.type == py.QUIT: #cierre de ventana 
                py.quit()  #cerrar Pygame
                sys.exit()  #cerrar el programa
            else:
                if event.type == py.MOUSEBUTTONDOWN and event.button == 1:  # Si se detecta un clic del botón izquierdo 
                    if boton_atras.collidepoint(event.pos):  # Clic dentro del rectángulo del botón atrás
                        instrucciones = False  # Salir de la página de instrucciones

def pagina_historia(ventana):
    historia = True
    while historia: 
        img_historia = py.image.load("imagenes/historia.jpg")
        img_historia = py.transform.scale(img_historia, (VENTANA_ANCHO, VENTANA_ALTO))
        ventana.blit(img_historia, (0,0))
        boton_siguente = boton("imagenes/boton_continuar.png", (ANCHO_BTN_SIGUENTE, ALTO_BTN_SIGUENTE), POS_SIGUENTE, ventana)
        py.display.update()

        for event in py.event.get():
                if event.type == py.QUIT:
                    py.quit()  #cerrar Pygame
                    sys.exit()  #cerrar el programa
                else:
                    if event.type == py.MOUSEBUTTONDOWN and event.button == 1:  # Si se detecta un clic del botón izquierdo 
                        if boton_siguente.collidepoint(event.pos):  # Clic dentro del rectángulo del botón siguente
                            historia = False  # Salir de la página de historia
                            pagina_jugar(ventana)

def pagina_jugar(ventana):
    py.mixer.music.load(musica_juego)
    py.mixer.music.play(-1)
    jugar = True
    
    while jugar: #bucle infinito hasta que se cumpla la condicion
        fondo_pantalla = py.image.load("imagenes/fondo_tablero2.jpg")
        fondo_pantalla = py.transform.scale(fondo_pantalla, (VENTANA_ANCHO, VENTANA_ALTO))
        ventana.blit(fondo_pantalla, (0, 0))

        #tableros + pos
        dibujar_tablero(ventana, TABLERO_JUGADOR, POS_TABLERO_JUGADOR)
        dibujar_tablero(ventana, TABLERO_CPU, POS_TABLERO_CPU, ocultar_barcos=True, ocultar_powerUP=True)
        #Dibujar el cursor en el tablero de la CPU(bot)
        dibujar_cursor(ventana, POS_CURSOR, POS_TABLERO_CPU)
        py.display.update()#actualiza la pantalla
        
        for event in py.event.get():
            if event.type == py.QUIT:
                py.quit()
                sys.exit()
            else:
                if event.type == py.KEYDOWN: #si se presiona una tecla
                    mover_cursor(event.key)
                    if event.key == py.K_RETURN:  #Disparo con ENTER
                        fila, col = POS_CURSOR #almacena la pos actual del cursor del jugador
                        if TABLERO_CPU[fila][col] == 0:
                            TABLERO_CPU[fila][col] = 2  # Marcar como agua
                            movimiento_cpu(TABLERO_JUGADOR)  # Movimiento de la CPU
                        else:
                            if TABLERO_CPU[fila][col] == 1:
                                TABLERO_CPU[fila][col] = 3  # Marcar como golpe
                                movimiento_cpu(TABLERO_JUGADOR)  # Movimiento de la CPU
                            else:
                                if TABLERO_CPU[fila][col] == 4:
                                    ataque_horizontal(TABLERO_CPU, fila)
                                    TABLERO_CPU[fila][col] = 6
                                    movimiento_cpu(TABLERO_JUGADOR)  # Movimiento de la CPU
                                else:
                                    if TABLERO_CPU[fila][col] == 5:
                                        ataque_vertical(TABLERO_CPU, col)
                                        TABLERO_CPU[fila][col] = 7
                                        movimiento_cpu(TABLERO_JUGADOR)  # Movimiento de la CPU
                                          

            #Verificar si alguno de los jugadores ha perdido todos sus barcos
            if contar_barcos(TABLERO_JUGADOR) == 0:
                jugar = False 
                pagina_derrota(ventana) #lleva a la pantalla de derrota
            else:
                if contar_barcos(TABLERO_CPU) == 0:
                    jugar = False
                    pagina_victoria(ventana) #lleva a la pantalla de victoria

def ataque_horizontal(tablero, fila):
    for col in range(TAMANO_TABLERO):
        if tablero[fila][col] == 0:
            tablero[fila][col] = 2 #marca agua
        else:
            if tablero[fila][col] == 1:
                tablero[fila][col] = 3 #barco quemado

def ataque_vertical(tablero, col):
    for fila in range(TAMANO_TABLERO):
        if tablero[fila][col] == 0:
            tablero[fila][col] = 2
        else:
            if tablero[fila][col] == 1:
                tablero[fila][col] = 3

def pagina_victoria(ventana):
    py.mixer.music.load(musica_victoria)
    py.mixer.music.play(-1)
    victoria = True
    victoria = True
    while victoria: 
        img_victoria = py.image.load("imagenes/victoria.jpg")
        img_victoria = py.transform.scale(img_victoria, (VENTANA_ANCHO, VENTANA_ALTO))
        ventana.blit(img_victoria, (0,0))
        boton_atras = boton("imagenes/boton_volver.png", (ANCHO_BTN_ATRAS, ALTO_BTN_ATRAS), POS_ATRAS, ventana)
        py.display.update()

        for event in py.event.get():
                if event.type == py.QUIT:
                    py.quit()  #cerrar Pygame
                    sys.exit()  #cerrar el programa
                else:
                    if event.type == py.MOUSEBUTTONDOWN and event.button == 1:  # Si se detecta un clic del botón izquierdo 
                        if boton_atras.collidepoint(event.pos):  # Clic dentro del rectángulo del botón atrás
                            victoria = True # Salir de la página
                            reiniciar_juego()
                            main()

def pagina_derrota(ventana):
    py.mixer.music.load(musica_derrota)
    py.mixer.music.play(-1)
    derrota = True
    while derrota: 
        img_derrota = py.image.load("imagenes/derrota.jpg")
        img_derrota = py.transform.scale(img_derrota, (VENTANA_ANCHO, VENTANA_ALTO))
        ventana.blit(img_derrota, (0,0))
        boton_atras = boton("imagenes/boton_volver.png", (ANCHO_BTN_ATRAS, ALTO_BTN_ATRAS), POS_ATRAS, ventana)
        py.display.update()

        for event in py.event.get():
                if event.type == py.QUIT:
                    py.quit()  #cerrar Pygame
                    sys.exit()  #cerrar el programa
                else:
                    if event.type == py.MOUSEBUTTONDOWN and event.button == 1:  # Si se detecta un clic del botón izquierdo 
                        if boton_atras.collidepoint(event.pos):  # Clic dentro del rectángulo del botón volver
                            derrota = False  # Salir de la página
                            reiniciar_juego()
                            main()

def dibujar_tablero(ventana, tablero, pos_tablero, ocultar_barcos=False, ocultar_powerUP=False):
    for fila in range(TAMANO_TABLERO):
        for col in range(TAMANO_TABLERO):
            rect = py.Rect(pos_tablero[0] + col * TAMANO_CELDA, pos_tablero[1] + fila * TAMANO_CELDA, TAMANO_CELDA, TAMANO_CELDA)
            py.draw.rect(ventana, NEGRO, rect, 1)  # Borde negro del cuadro

            if tablero[fila][col] == 2:  # Agua
                ventana.blit(BOMBA, rect)
            else:
                if tablero[fila][col] == 3:  # Barco golpeado
                    ventana.blit(BARCO_FUEGO, rect)
                else:
                    if tablero[fila][col] == 6:  # Power-up horizontal
                        ventana.blit(POWER_UP_HORIZONTAL, rect)
                    else:
                        if tablero[fila][col] == 7:  # Power-up vertical
                            ventana.blit(POWER_UP_VERTICAL, rect)
                        else:
                            if not ocultar_barcos:
                                if tablero[fila][col] == 1:  # Barco sin ocultar
                                    ventana.blit(BARCO, rect)
                                else:
                                    ventana.blit(NIEBLA, rect)
                            else:
                                if ocultar_barcos:
                                    if tablero[fila][col] == 1 or 4 or 5 or 0:
                                        ventana.blit(NIEBLA, rect)
            

def movimiento_cpu(tablero):
    while True:
        fila = random.randint(0, TAMANO_TABLERO - 1)
        col = random.randint(0, TAMANO_TABLERO - 1)
        if tablero[fila][col] == 0:
            tablero[fila][col] = 2  # Marcar el disparo en el tablero
            break #termina el bucle while
        else:
            if tablero[fila][col] == 1:
                tablero[fila][col] = 3  # Marcar como golpe
                break #termina el bucle while
            else:
                if tablero[fila][col] == 4:
                    ataque_horizontal(tablero, fila)
                    TABLERO_JUGADOR[fila][col] = 6
                    break
                if tablero[fila][col] == 5:
                    ataque_vertical(tablero, col)
                    TABLERO_JUGADOR[fila][col] = 7
                    break

def mover_cursor(tecla):
    if tecla == py.K_w and POS_CURSOR[0] > 0:
        POS_CURSOR[0] -= 1
    else:
        if tecla == py.K_s and POS_CURSOR[0] < TAMANO_TABLERO - 1:
            POS_CURSOR[0] += 1
        else:
            if tecla == py.K_a and POS_CURSOR[1] > 0:
                POS_CURSOR[1] -= 1
            else:
                if tecla == py.K_d and POS_CURSOR[1] < TAMANO_TABLERO - 1:
                    POS_CURSOR[1] += 1

def dibujar_cursor(ventana, POS_CURSOR, pos_tablero):
    rect = py.Rect(pos_tablero[0] + POS_CURSOR[1] * TAMANO_CELDA, pos_tablero[1] + POS_CURSOR[0] * TAMANO_CELDA, TAMANO_CELDA, TAMANO_CELDA)
    py.draw.rect(ventana, ROJO, rect, 2)

def contar_barcos(tablero):
    total_barcos = 0 
    for fila in tablero: 
        total_barcos += fila.count(1)  # Suma la cantidad de celdas con barcos en la fila actual
    return total_barcos 

def reiniciar_juego():
    # Reiniciar los tableros vacíos
    global TABLERO_JUGADOR, TABLERO_CPU, POS_CURSOR #usa variables de otras funciones

    #tableros vacíos
    TABLERO_JUGADOR = []
    for i in range(TAMANO_TABLERO):
        b=[]
        for j in range(TAMANO_TABLERO):
            b.append(0)
        TABLERO_JUGADOR.append(b)

    TABLERO_CPU = []
    for i in range(TAMANO_TABLERO):
        b=[]
        for j in range(TAMANO_TABLERO):
            b.append(0)
        TABLERO_CPU.append(b)
    
    # Posicionar barcos y power-ups nuevamente
    posicionar_objetos(TABLERO_JUGADOR)
    posicionar_objetos(TABLERO_CPU)
    
    # Reiniciar la posición del cursor
    POS_CURSOR = [0, 0]

def main():
    py.mixer.music.load(musica_menu)
    py.mixer.music.play(-1)
    #img de fondo con sus dimensiones
    fondo = py.image.load("imagenes/inicio.jpg")
    fondo = py.transform.scale(fondo, (VENTANA_ANCHO, VENTANA_ALTO))
    
    while True:
        ventana.blit(fondo, (0, 0))
        
        boton_jugar = boton("imagenes/boton_jugar.png", (ANCHO_BTN_JUGAR, ALTO_BTN_JUGAR), POS_JUGAR, ventana)
        boton_instrucciones = boton("imagenes/boton_instrucciones.png", (ANCHO_BTN_INSTRUCCIONES, ALTO_BTN_INSTRUCCIONES), POS_INSTRUCCIONES, ventana)
        py.display.update() #Actualizar pantalla
        
        for event in py.event.get():
            if event.type == py.QUIT:
                py.quit() #termina de ejecutar pygame
                sys.exit() #termina la ejecucion de python
            else:
                if event.type == py.MOUSEBUTTONDOWN and event.button == 1: #si se detecta un clic del botón izquierdo del ratón
                    if boton_instrucciones.collidepoint(event.pos):  #si el clic ocurre dentro del botón de instrucciones
                        pagina_instrucciones(ventana) #se invoca a la función para mostrar la página de instrucciones
                    if boton_jugar.collidepoint(event.pos):
                        pagina_historia(ventana)
main()