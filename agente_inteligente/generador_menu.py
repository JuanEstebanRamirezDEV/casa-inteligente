from openai import OpenAI
from typing import List, Dict, Optional, Tuple

class GeneradorMenu:
    def __init__(self, api_key: str, gestor_usuarios, gestor_inventario):
        """
        Inicializa el generador de menú
        
        Args:
            api_key (str): API key de OpenAI
            gestor_usuarios (GestorUsuarios): Instancia del gestor de usuarios
            gestor_inventario (GestorInventario): Instancia del gestor de inventario
        """
        self.client = OpenAI(api_key=api_key)
        self.gestor_usuarios = gestor_usuarios
        self.gestor_inventario = gestor_inventario

    def generar_menu(self, usuario_id: int) -> Tuple[Optional[str], Optional[List[Dict]]]:
        """
        Genera un menú personalizado para un usuario específico
        
        Args:
            usuario_id (int): ID del usuario
            
        Returns:
            Tuple[Optional[str], Optional[List[Dict]]]: Tupla con el menú generado y la lista de ingredientes a descontar
        """
        # Obtener información del usuario
        restricciones = self.gestor_usuarios.obtener_restricciones(usuario_id)
        usuarios = self.gestor_usuarios.obtener_usuarios()
        usuario = next((u for u in usuarios if u['id'] == usuario_id), None)
        
        if not usuario:
            print(f"Usuario {usuario_id} no encontrado")
            return None, None
            
        # Obtener inventario disponible
        inventario = self.gestor_inventario.obtener_inventario_disponible()
        
        # Preparar el prompt para OpenAI
        prompt = self._crear_prompt_menu(usuario, restricciones, inventario)
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": """Eres un asistente experto en nutrición y cocina que genera menús personalizados.
                    IMPORTANTE: Para cada plato, debes especificar los ingredientes usando EXACTAMENTE los mismos nombres que aparecen en el inventario, y especificar las cantidades exactas en las unidades correctas (kg o lts, g o ml).
                    El formato debe ser:
                    [Tiempo de comida]
                    Nombre del plato:
                    Ingredientes:
                    - [nombre_exacto_ingrediente]: [cantidad] [unidad]"""},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2000,
                temperature=0.7
            )
            
            menu = response.choices[0].message.content
            # Extraer los ingredientes necesarios del menú generado
            ingredientes_necesarios = self._extraer_ingredientes(menu)
            
            return menu, ingredientes_necesarios
            
        except Exception as e:
            print(f"Error al generar menú: {e}")
            return None, None

    def _crear_prompt_menu(self, usuario: Dict, restricciones: str, inventario: List[Dict]) -> str:
        """
        Crea el prompt para la generación del menú
        
        Args:
            usuario (Dict): Información del usuario
            restricciones (str): Restricciones alimentarias del usuario
            inventario (List[Dict]): Lista de productos en inventario
            
        Returns:
            str: Prompt formateado para OpenAI
        """
        # Formatear el inventario disponible
        inventario_str = "\n".join([
            f"- {item['nombre']}: {item['cantidad']} {item['unidad']}"
            for item in inventario
        ])
        
        return f"""
        Crea un menú SOLO PARA UN DÍA (almuerzo, comida y cena) para {usuario['nombre']} en español.
        Restricciones: {restricciones if restricciones else 'Ninguna'}  
        Ingredientes disponibles (usa SOLO y EXACTAMENTE estos nombres y cantidades):  
        {inventario_str}
        Reglas: Usa únicamente los ingredientes listados. No excedas las cantidades disponibles. Especifica las cantidades exactas en las unidades correctas en gramos (g) o mililitros (ml).
        Detalla cada comida así:  
        [TIEMPO]  
        Plato:  
        Ingredientes:  
        - [nombre]: [cantidad] [unidad]
        """
    
    def _extraer_ingredientes(self, menu: str) -> List[Dict]:
        """
        Extrae la lista de ingredientes y cantidades del menú generado,
        manejando múltiples unidades de medida y realizando las conversiones necesarias
        
        Args:
            menu (str): Menú generado
            
        Returns:
            List[Dict]: Lista de diccionarios con los ingredientes y cantidades validados
        """
        ingredientes = []
        lineas = menu.split('\n')
        
        # Obtener el inventario actual para validación
        inventario = self.gestor_inventario.obtener_inventario_completo()
        inventario_dict = {item['nombre']: item for item in inventario}
        
        # Diccionario de conversiones a kg y litros
        conversiones = {
            # Conversiones para peso
            'g': {'to': 'kg', 'factor': 0.001},    
            'gr': {'to': 'kg', 'factor': 0.001},     
            'gramos': {'to': 'kg', 'factor': 0.001}, 
            'kg': {'to': 'kg', 'factor': 1},        
            'kilos': {'to': 'kg', 'factor': 1},
            'kilogramos': {'to': 'kg', 'factor': 1},
            
            # Conversiones para volumen
            'ml': {'to': 'lts', 'factor': 0.001},  
            'mililitros': {'to': 'lts', 'factor': 0.001},
            'l': {'to': 'lts', 'factor': 1},     
            'litros': {'to': 'lts', 'factor': 1},
            'lts': {'to': 'lts', 'factor': 1}
        }
        
        for linea in lineas:
            if linea.strip().startswith('-'):
                partes = linea.replace('-', '').strip().split(':')
                if len(partes) == 2:
                    nombre = partes[0].strip()
                    cantidad_parts = partes[1].strip().split()
                    
                    if nombre in inventario_dict:
                        if len(cantidad_parts) >= 2:
                            try:
                                cantidad = float(cantidad_parts[0])
                                unidad_original = cantidad_parts[1].lower()
                                
                                # Obtener la unidad esperada del inventario
                                unidad_inventario = inventario_dict[nombre]['unidad']
                                
                                # Verificar si la unidad necesita conversión
                                if unidad_original in conversiones:
                                    # Verificar que el tipo de unidad coincida (peso con peso, volumen con volumen)
                                    if conversiones[unidad_original]['to'] == unidad_inventario:
                                        # Convertir la cantidad a la unidad del inventario
                                        cantidad_convertida = cantidad * conversiones[unidad_original]['factor']
                                        
                                        # Verificar que hay suficiente cantidad en inventario
                                        if cantidad_convertida <= inventario_dict[nombre]['cantidad']:
                                            ingredientes.append({
                                                'nombre': nombre,
                                                'cantidad': cantidad_convertida,
                                                'unidad': unidad_inventario
                                            })
                                            print(f"Convertido: {cantidad} {unidad_original} -> {cantidad_convertida} {unidad_inventario} de {nombre}")
                                        else:
                                            print(f"Advertencia: Cantidad insuficiente de {nombre} en inventario. "
                                                f"Solicitado: {cantidad_convertida} {unidad_inventario}, "
                                                f"Disponible: {inventario_dict[nombre]['cantidad']} {unidad_inventario}")
                                    else:
                                        print(f"Error: Unidad incompatible para {nombre}. "
                                            f"No se puede convertir de {unidad_original} a {unidad_inventario}")
                                else:
                                    print(f"Advertencia: Unidad no reconocida: {unidad_original} para {nombre}")
                            except ValueError:
                                print(f"Error al procesar la cantidad para {nombre}")
                                continue
                    else:
                        print(f"Advertencia: Ingrediente '{nombre}' no encontrado en inventario")
        
        return ingredientes