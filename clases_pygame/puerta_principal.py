import pygame

class PuertaPrincipal():
  def __init__(self, x, y):
    self.abierta = False # El estado de la puerta 
    self.rect = pygame.Rect((x, y, 6, 42)) # La figura base de la puerta
  
  # Función para dibujar la puerta
  def dibujar(self, ventana):
    # Si no está abierta dibujar la puerta 
    if not self.abierta:
      pygame.draw.rect(ventana, (205, 138, 108), self.rect)