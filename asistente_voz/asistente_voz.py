import speech_recognition as sr
from gtts import gTTS
import pygame
import os
import time

class AsistenteVoz:
    """
    Clase para gestionar un asistente de voz interactivo.

    Este asistente permite reconocer comandos hablados, procesarlos, y ejecutar acciones predefinidas.
    Utiliza servicios de reconocimiento de voz y síntesis de texto a voz para interactuar con el usuario.

    Atributos:
        ejecutando (bool): Indica si el asistente está activo.
        r (sr.Recognizer): Instancia del reconocedor de voz de SpeechRecognition.
        mic (sr.Microphone): Micrófono para captar audio del usuario.
        palabra_clave (str): Palabra clave necesaria para activar las órdenes (por defecto, "lupe").
        habitaciones (list[str]): Lista de habitaciones disponibles para comandos.
        ordenes (dict): Diccionario que contiene las órdenes y sus variantes asociadas.
    
    Métodos:
        hablar(texto): Convierte texto en audio y lo reproduce para responder al usuario.
        limpiar_texto(texto): Limpia un texto eliminando palabras irrelevantes.
        procesar_texto(texto): Procesa el texto y busca una coincidencia con las variantes de órdenes.
        escuchar_comando(): Escucha un comando del usuario y lo procesa.
        iniciar(): Inicia el asistente en un bucle continuo mientras esté activo.
    """
    def __init__(self, callback_accion=None):
        self.ejecutando = True  
        self.r = sr.Recognizer()
        self.mic = sr.Microphone()
        self.callback_accion = callback_accion
        pygame.mixer.init()
        self.palabra_clave = "lupe"
        
        # Habitaciones disponibles
        self.habitaciones = ["cocina", "sala", "comedor", "cuarto uno", "cuarto dos", "cuarto tres", "baño uno", "baño dos", "baño tres"]
        
        self.ordenes = {}
        orden_id = 1
        
        # Órdenes para encender luces
        for habitacion in self.habitaciones:
            self.ordenes[orden_id] = {
                "accion": f"encender la luz de {habitacion}",
                "variantes": [
                    f"prende luz {habitacion}", f"prende luces {habitacion}",
                    f"prender luz {habitacion}", f"prender luces {habitacion}",
                    f"encender luz {habitacion}", f"encender luces {habitacion}",
                    f"enciende luz {habitacion}", f"enciende luces {habitacion}",
                    f"activa luz {habitacion}", f"activa luces {habitacion}"
                ]
            }
            orden_id += 1
        
        # Órdenes para apagar luces
        for habitacion in self.habitaciones:
            self.ordenes[orden_id] = {
                "accion": f"apagar la luz de {habitacion}",
                "variantes": [
                    f"apaga luz {habitacion}", f"apaga luces {habitacion}",
                    f"apagar luz {habitacion}", f"apagar luces {habitacion}",
                    f"desactiva luz {habitacion}", f"desactiva luces {habitacion}"
                ]
            }
            orden_id += 1
            
        # Órdenes para todas las luces
        self.ordenes[orden_id] = {
            "accion": "encender todas las luces",
            "variantes": [
                "prende todas luces", "prender todas luces","encender todas luces", "enciende todas luces",
                "activa todas luces","activar todas luces"
            ]
        }
        orden_id += 1
        
        self.ordenes[orden_id] = {
            "accion": "apagar todas las luces",
            "variantes": [
                "apaga todas luces", "desactiva todas luces",
                "apagar todas luces", "desactivar todas luces"
            ]
        }
        
        # Órdenes para la aspiradora
        orden_id += 1
        self.ordenes[orden_id] = {
            "accion": "encender la aspiradora",
            "variantes": [
                "enciende aspiradora", "enciendas aspiradora", "encender aspiradora",
                "prende aspiradora", "prender aspiradora", "prendas aspiradora"
            ]
        }
        
        orden_id += 1
        self.ordenes[orden_id] = {
            "accion": "apagar la aspiradora",
            "variantes": [
                "apagar aspiradora", "apaga aspiradora", "apagues aspiradora"
            ]
        }
        
        orden_id += 1
        
        # Órdenes para checar inventario bajo
        self.ordenes[orden_id] = {
            "accion": "revisar productos en inventario bajo",
            "variantes": [
                "checa inventario bajo", "verifica inventario bajo",
                "revisa inventario bajo", "productos hacen falta",
                "productos faltan", "revisar falta en casa"
            ]
        }
        orden_id += 1
        
        # Órdenes para generar menú del día
        nombres = ["adrián", "daniel", "eduardo","esteban","irving", "óscar", "yolanda"]
        for nombre in nombres:
            self.ordenes[orden_id] = {
                "accion": f"generar menú del día para {nombre}",
                "variantes": [
                    f"menú {nombre}", f"genera menú {nombre}",
                    f"crea menú {nombre}", f"qué comerá {nombre}",
                    f"menú día {nombre}", f"dame menú {nombre}"
                ]
            }
            orden_id += 1
        
        # Órdenes para ir a diferentes destinos
        destinos = ["escuela", "supermercado", "trabajo"]
        for destino in destinos:
            self.ordenes[orden_id] = {
                "accion": f"transportarte a {destino}",
                "variantes": [
                    f"ir a {destino}", f"ir {destino}",
                    f"vamos a {nombre}", f"vamos {nombre}"
                ]
            }
            orden_id += 1
        

    def hablar(self, texto):
        """
        Esta función toma un texto como entrada, lo convierte a audio usando el servicio de Google TTS (Google Text-to-Speech) en español, guarda temporalmente el archivo de audio, lo reproduce usando pygame y luego limpia el archivo temporal.
        """
        try:
            tts = gTTS(text=texto, lang='es')
            if os.path.exists("response.mp3"):
                try:
                    pygame.mixer.music.unload()
                    os.remove("response.mp3")
                except:
                    pass
            tts.save("response.mp3")
            pygame.mixer.music.load("response.mp3")
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            time.sleep(0.1)
            pygame.mixer.music.unload()
            if os.path.exists("response.mp3"):
                os.remove("response.mp3")
                
        except Exception as e:
            print(f"Error en la función hablar: {str(e)}")

    def limpiar_texto(self, texto):
        """
        Este método convierte el texto a minúsculas, elimina espacios en blanco adicionales y remueve palabras consideradas irrelevantes para un análisis o procesamiento posterior. Las palabras eliminadas están predefinidas en una lista de exclusión.
        """
        texto = texto.lower().strip()
        palabras_ignorar = ["por", "favor", "puedes", "podrías", "necesito", "quiero", "que",
                            "el", "la", "los", "las", "un", "una", "unos", "unas",
                            "me", "nos", "te", "les", "lo", "al", "del", "de", "para"]
        palabras = texto.split()
        palabras_filtradas = [palabra for palabra in palabras if palabra not in palabras_ignorar]
        return " ".join(palabras_filtradas)

    def procesar_texto(self, texto):
        """
        Este método limpia el texto utilizando el método 'limpiar_texto', lo compara con las variantes de órdenes almacenadas y, si encuentra una coincidencia, devuelve la acción asociada a la orden.
        """
        texto_limpio = self.limpiar_texto(texto)
        # print(f"Texto procesado: {texto_limpio}")
        
        for indice, datos_orden in self.ordenes.items():
            for variante in datos_orden["variantes"]:
                if variante in texto_limpio:
                    return {
                        "indice": indice,
                        "accion": datos_orden["accion"]
                    }
        
        return None

    def escuchar_comando(self):
        with self.mic as source:
            self.r.adjust_for_ambient_noise(source)
            try:
                # print("Escuchando...")
                audio = self.r.listen(source, timeout=None, phrase_time_limit=10)
                texto = self.r.recognize_google(audio, language='es-ES').lower()
                # print('Texto escuchado: {}'.format(texto))
                
                if texto.startswith(self.palabra_clave):
                    texto = texto[len(self.palabra_clave):].strip()
                    resultado = self.procesar_texto(texto)
                    if resultado:
                        self.hablar(f"Claro, voy a {resultado['accion']}")
                        # Llamar al callback si existe
                        if self.callback_accion:
                            self.callback_accion(resultado['indice'], resultado['accion'])
                        return resultado
                    else:
                        self.hablar("No he reconocido la orden. ¿Podrías repetirla por favor?")
                else:
                    print("No se detectó la palabra clave al inicio.")
                
            except sr.WaitTimeoutError:
                print("Tiempo de espera agotado")
            except sr.UnknownValueError:
                print("No te he entendido")
            except sr.RequestError:
                print("Error en el servicio de reconocimiento de voz")

    def iniciar(self):
        """
        Este método da la bienvenida al usuario, explica cómo iniciar una orden usando la palabra clave, y entra en un bucle continuo mientras el asistente está activo. 
        En cada iteración, escucha un comando, lo procesa, y ejecuta la acción correspondiente si se reconoce una orden válida.
        """
        self.hablar("Hola, estoy lista para ayudarte. Di 'lupe' al inicio de cada orden.")
        while self.ejecutando:
            resultado = self.escuchar_comando()