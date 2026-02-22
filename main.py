# Importar librerías
import pygame 
from clases_pygame.persona import Persona
from clases_pygame.puerta_principal import PuertaPrincipal
from clases_pygame.luz import Luz
from clases_pygame.aspiradora import Aspiradora
from reconocimiento_facial.controladorReconocimiento import reconocer
from asistente_voz.controlador_asistente import ControladorAsistente
from agente_inteligente.controlador import CasaInteligenteController
from agente_inteligente.gestor_bd import GestorUsuarios, GestorInventario, GestorNotificaciones
from agente_inteligente.generador_menu import GeneradorMenu
from notificaciones.controlador import ControladorCorreo
from pygame.locals import * 

# Iniciar pygame
pygame.init()

# Título de la  ventana de juego
pygame.display.set_caption('Casa Inteligente')

# Constantes del juego
BG_COLOR = 'bisque1'
WIDTH, HEIGHT = 510, 500
FPS = 60

# Ajustes iniciales
ventana = pygame.display.set_mode((WIDTH, HEIGHT)) # Determinar ancho y alto de la ventana
clock = pygame.time.Clock()
run = True

# Cargar la imagen de la casa y función para mostrarla
plano_casa = pygame.image.load('./assets/casa.png').convert_alpha()
def mostrar_casa():
  plano_escalado = pygame.transform.scale(plano_casa, (WIDTH, HEIGHT))
  ventana.blit(plano_escalado, (0,0))

# Cargar la imagen de la persona y ajustarla
persona_sprite = pygame.image.load('./assets/personaje.png').convert_alpha()
persona_sprite = pygame.transform.scale(persona_sprite, (25, 25))

# Cargar la imagen de la aspiradora y ajustarla
aspiradora_sprite = pygame.image.load('./assets/aspiradora.png').convert_alpha()
aspiradora_sprite = pygame.transform.scale(aspiradora_sprite, (20, 20))

# Instanciaas de objetos de persona, puerta y aspiradora
persona = Persona(17, 283, persona_sprite)
puerta_principal = PuertaPrincipal(60, 278)
aspiradora = Aspiradora(215, 300, aspiradora_sprite)

# Instancias de todas las luces de las casas
luz_cocina = Luz(62, 321, 218, 174)
luz_sala = Luz(65, 177, 177, 147)
luz_comedor = Luz(242, 176, 263, 144)
luz_cuarto1 = Luz(63, 6, 158, 168)
luz_cuarto2 = Luz(355, 5, 150, 169)
luz_cuarto3 = Luz(350, 322, 155, 174)
luz_bano1 = Luz(219, 5, 63, 169)
luz_bano2 = Luz(283, 5, 72, 171)
luz_bano3 = Luz(283, 322, 66, 174)

# Arreglo con todos los muros de la casa
muros = [
  pygame.Rect(0, 3, 508, 4),
  pygame.Rect(60, 3, 4, 276),
  pygame.Rect(0, 3, 4, 270),
  pygame.Rect(60, 320, 4, 176),
  pygame.Rect(0, 320, 4, 176),
  pygame.Rect(0, 494, 508, 4),
  pygame.Rect(504, 5, 4, 489),
  pygame.Rect(63, 173, 124, 4),
  pygame.Rect(213, 173, 213, 4),
  pygame.Rect(456, 173, 49, 4),
  pygame.Rect(280, 6, 4, 168),
  pygame.Rect(217, 4, 4, 144),
  pygame.Rect(354, 4, 4, 144),
  pygame.Rect(281, 320, 4, 175),
  pygame.Rect(348, 322, 4, 136),
  pygame.Rect(283, 320, 69, 4),
  pygame.Rect(388, 319, 116, 4),
  pygame.Rect(60, 467, 195, 4),
  pygame.Rect(251, 354, 4, 113),
  pygame.Rect(242, 325, 4, 32),
  pygame.Rect(242, 324, 42, 4)
]

# Arreglo con los miembros de la casa según el orden de reconocimiento
miembros = ['Adrian', 'Daniel', 'Eduardo', 'Esteban', 'Irving', 'Oscar', 'Yolanda']

# Instancia del controlador del asistente
asistente = ControladorAsistente()
asistente_indice = 0
asistente_accion = ''

# Crear instancias
gestor_usuarios = GestorUsuarios()
gestor_inventario = GestorInventario()
gestor_notificaciones = GestorNotificaciones()
generador_menu = GeneradorMenu(
    #Aquí va la API KEY
    gestor_usuarios,
    gestor_inventario
)

# Crear controlador
controlador_nutricion = CasaInteligenteController(
    gestor_usuarios,
    gestor_inventario,
    generador_menu,
    gestor_notificaciones
)

# Variables necesarias para el menú 
menu = ''
ingredientes = []

# Controlador del correo
correo = ControladorCorreo()

cocina_alacena = [
  pygame.Rect(60, 463, 195, 6),
  pygame.Rect(248, 354, 6, 113)
]

# Bucle principal
while run:
  clock.tick(FPS)
  
  for event in pygame.event.get():
    # Al cerrar la ventana terminar la ejecución del juego
    if event.type == pygame.QUIT:
      run = False
      break
    # Función de apoyo
    elif event.type == pygame.MOUSEBUTTONUP:
      x, y = pygame.mouse.get_pos()
      print(x, y)
  
  # si se necesita redimensionar
  if persona.redimensionar:
    ventana = pygame.display.set_mode((WIDTH, HEIGHT))
    persona.redimensionar = False
    
  # Rellenar la ventana y mostrar el plano de la casa
  ventana.fill(BG_COLOR)
  mostrar_casa()
    
  # Mover y mostrar a la aspiradora
  aspiradora.mover(muros, puerta_principal)
  aspiradora.dibujar(ventana) 
    
  # Mover y mostar a la persona  
  persona.mover(puerta_principal, muros, cocina_alacena)
  persona.dibujar(ventana)
  
  # Mostrar la puerta principal
  puerta_principal.dibujar(ventana)
  
  # Mostrar todas las luces de la casa
  luz_sala.mostrar_luz(ventana)
  luz_cocina.mostrar_luz(ventana)
  luz_comedor.mostrar_luz(ventana)
  luz_cuarto1.mostrar_luz(ventana)
  luz_cuarto2.mostrar_luz(ventana)
  luz_cuarto3.mostrar_luz(ventana)
  luz_bano1.mostrar_luz(ventana)
  luz_bano2.mostrar_luz(ventana)
  luz_bano3.mostrar_luz(ventana)
  
  # Si se identifico entrar a una persona y el asistente no se está ejecutando 
  if persona.identificado and not asistente.ejecutando:
    # Se activa el reconocimiento
    miembro = reconocer()
    # Si la persona es desconocida
    if miembro == 7:
      # Se crea una nueva instancia de persona
      persona = Persona(17, 283, persona_sprite)
      # Mandar correo a papás
      correo.enviar_correo('Persona desconocida intentó entrar a la casa', 4, 'Persona desconocida')
      correo.enviar_correo('Persona desconocida intentó entrar a la casa', 6, 'Persona desconocida')
    # Si la persona es conocida 
    else:
      print(f'Bienvenido {miembros[miembro]}')
      # Se enciende el asistente
      prueba = asistente.encender()
      print('Bienvenido')
      print(prueba)
  # Si se identifica salir una persona y el asistente se está ejecutando
  elif not persona.identificado and asistente.ejecutando:
    # El asistente se apaga
    asistente.apagar()
    print('Hasta la próxima')
    
  # Se obtiene el índice de la última instrucción que se le dio al ente
  asistente_indice, asistente_accion = asistente.obtener_ultima_accion()
  
  # Acciones del asistente 
  if asistente_indice == 1: # Encender luz cocina
    luz_cocina.estado = 1
  elif asistente_indice == 2: # Encender luz sala
    luz_sala.estado = 1
  elif asistente_indice == 3: # Encender luz comedor
    luz_comedor.estado = 1
  elif asistente_indice == 4: # Encender luz cuarto 1 
    luz_cuarto1.estado = 1
  elif asistente_indice == 5: # Encender luz cuarto 2
    luz_cuarto2.estado = 1
  elif asistente_indice == 6: # Encender luz cuarto 3 
    luz_cuarto3.estado = 1
  elif asistente_indice == 7: # Encender luz baño 1
    luz_bano1.estado = 1
  elif asistente_indice == 8: # Encender luz baño 2
    luz_bano2.estado = 1
  elif asistente_indice == 9: # Encender luz baño 3
    luz_bano3.estado = 1
  elif asistente_indice == 10: # Apagar luz cocina
    luz_cocina.estado = 0
  elif asistente_indice == 11: # Apagar luz sala
    luz_sala.estado = 0
  elif asistente_indice == 12: # Apagar luz comedor
    luz_comedor.estado = 0
  elif asistente_indice == 13: # Apagar luz cuarto 1
    luz_cuarto1.estado = 0
  elif asistente_indice == 14: # Apagar luz cuarto 2
    luz_cuarto2.estado = 0
  elif asistente_indice == 15: # Apagar luz cuarto 3
    luz_cuarto3.estado = 0
  elif asistente_indice == 16: # Apagar luz baño 1
    luz_bano1.estado = 0
  elif asistente_indice == 17: # Apagar luz baño 2
    luz_bano2.estado = 0
  elif asistente_indice == 18: # Apagar luz baño 3
    luz_bano3.estado = 0
  elif asistente_indice == 19: # Encender todas las luces
    luz_cocina.estado = 1
    luz_sala.estado = 1
    luz_comedor.estado = 1
    luz_cuarto1.estado = 1
    luz_cuarto2.estado = 1
    luz_cuarto3.estado = 1
    luz_bano1.estado = 1
    luz_bano2.estado = 1
    luz_bano3.estado = 1
  elif asistente_indice == 20: # Apagar todas las luces
    luz_cocina.estado = 0
    luz_sala.estado = 0
    luz_comedor.estado = 0
    luz_cuarto1.estado = 0
    luz_cuarto2.estado = 0
    luz_cuarto3.estado = 0
    luz_bano1.estado = 0
    luz_bano2.estado = 0
    luz_bano3.estado = 0
  elif asistente_indice == 21: # Encender la aspiradora
    aspiradora.encendida = True
  elif asistente_indice == 22: # Apagar la aspiradora
    aspiradora.encendida = False
  elif asistente_indice == 23: # Obtener el inventario abajo
    # Obtener solo el nombre de los ingredientes bajos y ponerlo en un string para el mensaje
    ingredientes = controlador_nutricion.obtener_productos_bajos()
    ingredientes_bajos = []
    mensaje = 'Hay bajo inventario de los siguientes productos: \n'
    for i, ingrediente in enumerate(ingredientes):
      mensaje += f'{i+1}.- {ingrediente['nombre']} \n'
      
    # Mandar correo a papás
    correo.enviar_correo(mensaje, 4, 'Inventario bajo')
    correo.enviar_correo(mensaje, 6, 'Inventario bajo')
  
  elif asistente_indice == 24: # Generar menú para Adrian
    menu, ingredientes = controlador_nutricion.generar_menu(1)
    controlador_nutricion.descontar_alimento(ingredientes)
    correo.enviar_correo(menu, 0, 'Menú para Adrian')
  elif asistente_indice == 25: # Generar menú para Daniel
    menu, ingredientes = controlador_nutricion.generar_menu(2)
    controlador_nutricion.descontar_alimento(ingredientes)
    correo.enviar_correo(menu, 1, 'Menú para Daniel')
  elif asistente_indice == 26: # Generar menú para Eduardo
    menu, ingredientes = controlador_nutricion.generar_menu(3)
    controlador_nutricion.descontar_alimento(ingredientes)
    correo.enviar_correo(menu, 2, 'Menú para Eduardo')
  elif asistente_indice == 27: # Generar menú para Esteban
    menu, ingredientes = controlador_nutricion.generar_menu(4)
    controlador_nutricion.descontar_alimento(ingredientes)
    correo.enviar_correo(menu, 3, 'Menú para Esteban')
  elif asistente_indice == 28: # Generar menú para Irving
    menu, ingredientes = controlador_nutricion.generar_menu(5)
    controlador_nutricion.descontar_alimento(ingredientes)
    correo.enviar_correo(menu, 4, 'Menú para Irving')
  elif asistente_indice == 29: # Generar menú para Oscar
    menu, ingredientes = controlador_nutricion.generar_menu(6)
    controlador_nutricion.descontar_alimento(ingredientes)
    correo.enviar_correo(menu, 5, 'Menú para Oscar')
  elif asistente_indice == 30: # Generar menú para Yolanda
    menu, ingredientes = controlador_nutricion.generar_menu(7) 
    controlador_nutricion.descontar_alimento(ingredientes)
    correo.enviar_correo(menu, 6, 'Menú para Yolanda')
  elif asistente_indice == 31: # Ir a la escuela 
    persona.destino = 0
  elif asistente_indice == 32: # Ir al supermercado
    persona.destino = 1
  elif asistente_indice == 33: # Ir al trabajo
    persona.destino = 2
  
  # Actualizar la pantalla
  pygame.display.flip()
  
# Terminar el programa
pygame.quit()
quit()