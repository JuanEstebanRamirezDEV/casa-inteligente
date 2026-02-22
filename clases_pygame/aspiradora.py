import pygame 
import random 

class Aspiradora():
  def __init__(self, x, y, sprite):
    self.rect = pygame.Rect((x, y, 20, 20)) # Figura base de la aspiradora 
    self.sprite = sprite # Recuperar la imagen
    self.direccion = 0 # Dirección en la que va la aspiradora 
    self.encendida = False # Variable de encendido o apagado
    self.pasos = 0 # Cuantos pasos a dado la aspiradora en x dirección
    self.limite = 0 # El límite de pasos que puede dar la aspiradora en una dirección
    
  # Función para mover la aspiradora 
  def mover(self, muros, puerta):
    # Velocidad a la que se mueve la aspiradora 
    VEL_ASPIRADORA = 1 
    
    # Función para cambiar el límite y la dirección de la aspiradora aleatoriamente
    def cambiar_limite():
      self.pasos = 0
      self.limite = random.randint(32, 320)
      self.direccion = random.randint(0, 3)
    
    # Función para checar colisiones con muros
    def checar_muros():
      for muro in muros:
        if self.rect.colliderect(muro):
          return True
      if self.rect.colliderect(puerta):
        return True

    # Si la aspiradora está encendida
    if self.encendida:
      # Si la dirección es hacia arriba
      if self.direccion == 0:
        self.rect.y -= VEL_ASPIRADORA
        self.pasos += 1
        # Si choca con un muro o llega al límite de pasos se regresa y llama a la función
        if checar_muros() or self.pasos >= self.limite:
          self.rect.y += VEL_ASPIRADORA
          cambiar_limite()
      # Si la dirección es hacia la derecha
      elif self.direccion == 1:
        self.rect.x += VEL_ASPIRADORA
        self.pasos += 1
        if checar_muros() or self.pasos >= self.limite:
          self.rect.x -= VEL_ASPIRADORA
          cambiar_limite()
      # Si la dirección es hacia abajo
      elif self.direccion == 2:
        self.rect.y += VEL_ASPIRADORA
        self.pasos += 1
        if checar_muros() or self.pasos >= self.limite:
          self.rect.y -= VEL_ASPIRADORA
          cambiar_limite()
      # Si la dirección es hacia la izquierda
      elif self.direccion == 3:
        self.rect.x -= VEL_ASPIRADORA
        self.pasos += 1
        if checar_muros() or self.pasos >= self.limite:
          self.rect.x += VEL_ASPIRADORA
          cambiar_limite()

  # Mostrar el dibujo de la aspiradora 
  def dibujar(self, ventana):
    # pygame.draw.rect(ventana, (255, 0, 0), self.rect)
    ventana.blit(self.sprite, (self.rect.x, self.rect.y))