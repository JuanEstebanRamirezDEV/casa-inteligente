import pygame
import sys
import time

class DestinationSimulator:
    def __init__(self):
        # Inicializar pygame
        pygame.init()

        # Configurar pantalla
        self.WIDTH, self.HEIGHT = 1000, 638  # Modificado de 1500 a 1000
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Carrito de Destinos")

        # Colores
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)

        # Reloj para controlar FPS
        self.clock = pygame.time.Clock()

        # Cargar imágenes
        self.cielo_img = pygame.image.load("./assets/Cielo.png")
        self.cielo_img = pygame.transform.scale(self.cielo_img, (self.WIDTH, 500))

        self.car_img = pygame.image.load("./assets/Carro.png")
        self.car_img = pygame.transform.scale(self.car_img, (100, 50))
        # Crear versión volteada del carro
        self.car_img_flipped = pygame.transform.flip(self.car_img, True, False)

        self.tope_img = pygame.image.load("./assets/Tope.png")
        self.tope_img = pygame.transform.scale(self.tope_img, (150, 135))

        self.persona_img = pygame.image.load("./assets/Persona.png")
        self.persona_img = pygame.transform.scale(self.persona_img, (70, 50))

        # Cargar imágenes de lugares
        self.casa_img = pygame.image.load("./assets/CasaCohera.png")
        self.casa_img = pygame.transform.scale(self.casa_img, (150, 100))

        self.carretera_img = pygame.image.load("./assets/Carretera.png")
        self.carretera_img = pygame.transform.scale(self.carretera_img, (self.WIDTH, 280))

        self.supermercado_img = pygame.image.load("./assets/Supermercado.png")
        self.supermercado_img = pygame.transform.scale(self.supermercado_img, (200, 150))

        self.escuela_img = pygame.image.load("./assets/Escuela.png")
        self.escuela_img = pygame.transform.scale(self.escuela_img, (250, 200))

        self.edificio_img = pygame.image.load("./assets/Edificio.png")
        self.edificio_img = pygame.transform.scale(self.edificio_img, (200, 150))

        # Posiciones de lugares actualizadas para dimensiones más pequeñas
        self.locations = {
            "Casa": (100, 530),
            "Supermercado": (900, 530),  # Ajustado de 1400 a 900
            "Escuela": (900, 530),       # Ajustado de 1400 a 900
            "Trabajo": (900, 530)        # Ajustado de 1400 a 900
        }

        # Configuraciones de la simulación
        self.tope_pos = (470, 520)  # Ajustado para pantalla más pequeña
        self.persona_ida_pos = (700, 520)  # Ajustado
        self.persona_regreso_pos = (300, 520)  # Ajustado

        # Variables de estado
        self.car_pos = list(self.locations["Casa"])
        self.destination = None
        self.destination_image = None
        self.start_time = None
        self.is_returning = False
        self.waiting_at_destination = False
        self.destination_wait_start = None

        # Configuraciones de movimiento
        self.total_journey_time = 30
        self.normal_speed = (max(loc[0] for loc in self.locations.values()) - self.locations["Casa"][0]) / self.total_journey_time
        self.slowdown_speed = self.normal_speed * 0.5
        self.slowdown_start = self.tope_pos[0] - 50
        self.slowdown_end = self.tope_pos[0] + 50

        # Estados de persona
        self.waiting_at_person = False
        self.wait_start_time = None
        self.wait_duration = 5
        self.show_person = False
        self.person_wait_finished = False
        self.time_spent_waiting = 0

        # Mapeo de destinos con imágenes
        self.destination_images = {
            "Casa": self.casa_img,
            "Supermercado": self.supermercado_img,
            "Escuela": self.escuela_img,
            "Trabajo": self.edificio_img
        }

    def set_destination(self, destination_index):
        """Establece el destino basado en el índice"""
        destinations = ["Escuela", "Supermercado", "Trabajo"]
        
        if 0 <= destination_index < len(destinations):
            self.destination = destinations[destination_index]
            self.destination_image = self.destination_images[self.destination]
            
            # Reiniciar variables de estado
            self.start_time = time.time()
            self.car_pos = list(self.locations["Casa"])
            self.time_spent_waiting = 0
            self.show_person = False
            self.waiting_at_person = False
            self.person_wait_finished = False
            self.is_returning = False
            self.waiting_at_destination = False
            
            return True
        return False

    def draw_map(self):
        """Dibuja el mapa, los lugares, el tope y la persona."""
        self.screen.fill(self.WHITE)
        
        # Dibujar cielo
        self.screen.blit(self.cielo_img, (0, 0))

        # Dibujar carretera
        self.screen.blit(self.carretera_img, (0, 450))
        
        # Dibujar imagen de casa (siempre fija)
        self.screen.blit(self.casa_img, (self.locations["Casa"][0] - self.casa_img.get_width() // 2, 
                                         self.locations["Casa"][1] - self.casa_img.get_height() - 50))
        
        # Etiqueta de casa
        font = pygame.font.Font(None, 24)
        casa_text = font.render("Casa", True, self.BLACK)
        self.screen.blit(casa_text, (self.locations["Casa"][0] - casa_text.get_width() // 2, 
                                     self.locations["Casa"][1] - self.casa_img.get_height() - 80))
        
        # Dibujar imagen de destino actual si existe
        if self.destination_image and self.destination != "Casa":
            dest_pos = self.locations[self.destination]
            
            # Dibujar la imagen de destino
            self.screen.blit(self.destination_image, (dest_pos[0] - self.destination_image.get_width() // 2, 
                                                      dest_pos[1] - self.destination_image.get_height() - 50))
            
            # Etiqueta
            text = font.render(self.destination, True, self.BLACK)
            self.screen.blit(text, (dest_pos[0] - text.get_width() // 2, 
                                    dest_pos[1] - self.destination_image.get_height() - 80))
        
        self.screen.blit(self.tope_img, (self.tope_pos[0] - 50, self.tope_pos[1] - 25))
        
        # Dibujar persona según la dirección del viaje
        if self.show_person and not self.person_wait_finished:
            persona_pos = self.persona_regreso_pos if self.is_returning else self.persona_ida_pos
            self.screen.blit(self.persona_img, (persona_pos[0] - 25, persona_pos[1] - 25))

    def move_car(self):
        """Mueve el carrito hacia el destino o de regreso a casa"""
        if not self.destination:
            return

        current_time = time.time()
        
        # Manejo de espera en el destino
        if self.waiting_at_destination:
            if current_time - self.destination_wait_start >= self.wait_duration:
                self.waiting_at_destination = False
                self.is_returning = True
                self.show_person = False
                self.person_wait_finished = False
                self.time_spent_waiting += self.wait_duration
            return

        # Manejo de espera con la persona
        if self.waiting_at_person:
            if current_time - self.wait_start_time >= self.wait_duration:
                self.waiting_at_person = False
                self.person_wait_finished = True
                self.time_spent_waiting += self.wait_duration
            return

        elapsed_time = current_time - self.start_time - self.time_spent_waiting
        
        # Definir velocidades y objetivos según dirección
        current_speed = self.normal_speed
        target_x = self.locations[self.destination][0] if not self.is_returning else self.locations["Casa"][0]
        
        # Zona de reducción de velocidad (tope)
        if self.slowdown_start <= self.car_pos[0] <= self.slowdown_end:
            current_speed = self.slowdown_speed
        
        # Lógica de aparición de persona
        if not self.is_returning:
            if self.car_pos[0] > self.slowdown_end and not self.show_person:
                self.show_person = True
        else:
            if self.car_pos[0] < self.slowdown_start and not self.show_person:
                self.show_person = True

        # Detención antes de la persona
        if self.show_person and not self.waiting_at_person and not self.person_wait_finished:
            persona_pos = self.persona_regreso_pos if self.is_returning else self.persona_ida_pos
            distance_to_person = abs(persona_pos[0] - self.car_pos[0])
            
            if distance_to_person <= 100:
                self.waiting_at_person = True
                self.wait_start_time = current_time
                return

        # Movimiento del carro
        if not self.is_returning:
            new_x = self.car_pos[0] + current_speed / 60
            self.car_pos[0] = min(new_x, target_x)
            
            # Llegada al destino
            if self.car_pos[0] >= target_x:
                self.waiting_at_destination = True
                self.destination_wait_start = current_time
        else:
            new_x = self.car_pos[0] - current_speed / 60
            self.car_pos[0] = max(new_x, target_x)
            
            # Llegada a casa
            if self.car_pos[0] <= target_x:
                self.destination = None
                self.start_time = None
                self.show_person = False
                self.waiting_at_person = False
                self.person_wait_finished = False
                self.is_returning = False

    def run(self):
        """Ejecuta la simulación"""
        while self.destination:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            # Dibujar elementos
            self.draw_map()
            self.move_car()
            
            # Dibujar el carro según la dirección
            car_image = self.car_img_flipped if self.is_returning else self.car_img
            self.screen.blit(car_image, (self.car_pos[0] - 25, self.car_pos[1] - 25))
            
            # Actualizar pantalla
            pygame.display.flip()
            self.clock.tick(60)