import pygame
from alacena import AlacenaApp
from Auto_Inteligente.carrito import DestinationSimulator

class Persona():
  def __init__(self, x, y, sprite):
    self.rect = pygame.Rect((x, y, 25, 25)) # Figura base de la persona
    self.rol = 'Irving' # Persona que accedió 
    self.sprite = sprite # Dibujo de la persona
    self.rotacion = 0 # Dirección a la que ve la persona
    self.identificado = False # Si la persona ya fue identificada
    self.redimensionar = False # Para redimensionar la pantalla después del carro
    self.destino = 4 # Determinar el destino al subirse al carro 
  # Función para mover a la persona
  def mover(self, puerta, muros, cocina):
    # Velocidad de la persona
    PLAYER_VEL = 3
    
    # Checar colisiones con muros
    def checar_muros():
      for muro in muros:
        if self.rect.colliderect(muro):
          return True
    
    # Recuperar las teclas presionadas
    teclas = pygame.key.get_pressed()
    
    # Si la tecla es la flecha hacia arriba
    if teclas[pygame.K_UP]:
      # Rotar el personaje 180 grados
      self.rotacion = 180
      # Mover en la dirección
      self.rect.y -= PLAYER_VEL
      # Si choca regresar
      if checar_muros():
        self.rect.y += PLAYER_VEL
    
    # Si la tecla es la flecha hacia abajo
    if teclas[pygame.K_DOWN]:
      self.rotacion = 0
      self.rect.y += PLAYER_VEL
      if checar_muros():
        self.rect.y -= PLAYER_VEL
    
    # Si la tecla es la flecha hacia la izquierda  
    if teclas[pygame.K_LEFT]:
      self.rotacion = 270
      self.rect.x -= PLAYER_VEL
      if checar_muros():
        self.rect.x += PLAYER_VEL
      if self.rect.x <= 0: # Si sale por el camino
        if self.destino != 4: # si hay destino trazado
          # Llama a la interfaz del carro
          carrito = DestinationSimulator()
          carrito.set_destination(self.destino)
          carrito.run()
          # Vuelve a los valores iniciales de la pantalla de la casa
          self.redimensionar = True
          self.rect.x = 17
          self.rect.y = 283
        else:
          self.rect.x += PLAYER_VEL
        
      
    # Si la tecla es la flecha hacia la derecha
    if teclas[pygame.K_RIGHT]:
      self.rotacion = 90
      self.rect.x += PLAYER_VEL
      if checar_muros():
        self.rect.x -= PLAYER_VEL
        
    if teclas[pygame.K_a]:
      for muro in cocina:
        if self.rect.colliderect(muro):
          alacena = AlacenaApp()
          alacena.ejecutar()
          
    # Si se choca con la puerta
    if self.rect.colliderect(puerta.rect):
      # Si la puerta no está abierta
      if not puerta.abierta:
        # Y si no se ha identificado a la persona 
        if not self.identificado:
          self.identificado = True
        else:
          self.identificado = False
      puerta.abierta = True
    else:
      puerta.abierta = False
        
      
  # Función para dibujar a la persona   
  def dibujar(self, ventana):
    # Rota a la persona según la dirección 
    persona = pygame.transform.rotate(self.sprite, self.rotacion)
    # pygame.draw.rect(ventana, (255, 0, 0), self.rect)
    ventana.blit(persona, (self.rect.x, self.rect.y))