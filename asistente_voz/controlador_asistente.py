from asistente_voz.asistente_voz import AsistenteVoz
import threading
import time

class ControladorAsistente:
    """
    Controlador para gestionar el ciclo de vida del asistente de voz.

    Esta clase permite encender y apagar el asistente de voz de manera controlada, utilizando un hilo independiente para su ejecución.

    Atributos:
        asistente (AsistenteVoz): Una instancia de la clase AsistenteVoz.
        hilo_asistente (threading.Thread): El hilo que ejecuta el asistente.
        ejecutando (bool): Indicador de si el asistente está en ejecución.

    Métodos:
        encender(): Inicia el asistente en un hilo independiente.
        apagar(): Detiene el asistente de manera controlada.
        manejar_accion(): Ejecuta un callback para guardar el indice y la acción de la orden
        obtener_ultima_accion(): Retorna la última acción válida y marca como leída la acción
    """
    def __init__(self):
        """
        Inicializa el controlador del asistente.

        Crea una instancia del asistente de voz y establece el estado inicial sdel asistente y su hilo.
        """
        self.asistente = AsistenteVoz(callback_accion=self.manejar_accion)
        self.hilo_asistente = None
        self.ejecutando = False
        # Variables para almacenar la última acción
        self.ultimo_indice = None
        self.ultima_accion = None
        # Variable de control para saber si hay una nueva acción
        self.nueva_accion = False
        
    def manejar_accion(self, indice, accion):
        """
        Callback que se ejecuta cuando el asistente reconoce una orden válida.
        Almacena el índice y la acción para que puedan ser accedidos desde el main.
        """
        self.ultimo_indice = indice
        self.ultima_accion = accion
        self.nueva_accion = True

    def obtener_ultima_accion(self):
        """
        Retorna la última acción y su índice, y marca como leída la acción
        """
        if self.nueva_accion:
            self.nueva_accion = False
            return self.ultimo_indice, self.ultima_accion
        return None, None

    def encender(self):
        """
        Inicia el asistente.
        Verifica si el asistente no está ya en ejecución, lo activa, y lanza su ejecución en un hilo independiente.
        """
        if not self.ejecutando:
            self.ejecutando = True
            self.asistente.ejecutando = True
            self.hilo_asistente = threading.Thread(target=self.asistente.iniciar)
            self.hilo_asistente.daemon = True
            self.hilo_asistente.start()

    def apagar(self):
        """
        Detiene el asistente.
        Cambia el estado del asistente y del controlador a no ejecutando, y espera un breve intervalo para asegurar que el hilo se detenga correctamente.
        """
        if self.ejecutando:
            self.ejecutando = False
            self.asistente.ejecutando = False
            time.sleep(1)
    
    def hacer_hablar(self,texto):
        """
        Hace hablar al asistente.
        """
        self.asistente.hablar(texto)