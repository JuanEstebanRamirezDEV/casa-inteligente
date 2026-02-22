import pygame
from pygame.locals import *

class Luz():
  def __init__(self, x, y, ancho, alto):
    self.x = x # Coordenada x 
    self.y = y # Coordenada y
    self.estado = 0 # Si está encendida o apagada
    self.ancho = ancho # El ancho de la luz
    self.alto = alto # El alto de la luz
    
  def encender_luz(self):
    # Crear una superficie para la luz
    surf_luz = pygame.Surface((400, 400))
    
    # Dimensiones del rectángulo de luz
    rect_width = self.ancho
    rect_height = self.alto
    
    # Dibujar rectangulos con diferentes intensidades para crear el gradiente
    for i in range(20):
        # Calcular el tamaño de cada rectángulo
        current_width = rect_width + i*20
        current_height = rect_height + i*20
        
        # Calcular la posición para centrar el rectángulo
        x = (400 - current_width) // 2
        y = (400 - current_height) // 2
        
        # Disminuir la intensidad mientras el rectángulo crece
        intensidad = int(45 * (1 - i/20))
        color = (intensidad, intensidad, 0)  # Color amarillo con intensidad variable
        
        pygame.draw.rect(surf_luz, color, 
                        (x, y, current_width, current_height))
        return surf_luz
    
  # Función para mostrar la luz 
  def mostrar_luz(self, ventana):
    # Si está encendida 
    if self.estado:
      # Dibujar la luz
      luz = self.encender_luz()
      # Posicionar la luz
      pos_luz = (self.x - luz.get_width() + 200 + (self.ancho / 2), self.y - luz.get_height() + 200 + (self.alto/2))
      # Difuminar la luz con el fondo (plano de la casa)
      ventana.blit(luz, pos_luz, special_flags=BLEND_RGB_ADD)
    