from typing import List, Dict, Optional

class CasaInteligenteController:
    def __init__(self, gestor_usuarios, gestor_inventario, generador_menu, gestor_notificaciones):
        """
        Inicializa el controlador con todas las dependencias necesarias
        
        Args:
            gestor_usuarios (GestorUsuarios): Gestor de usuarios
            gestor_inventario (GestorInventario): Gestor de inventario
            generador_menu (GeneradorMenu): Generador de menú
            gestor_notificaciones (GestorNotificaciones): Generador de notificaciones
        """
        self.gestor_usuarios = gestor_usuarios
        self.gestor_inventario = gestor_inventario
        self.generador_menu = generador_menu
        self.gestor_notificaciones = gestor_notificaciones

    # Métodos para gestión de usuarios
    def obtener_usuarios(self) -> List[Dict]:
        """
        Obtiene la lista de todos los usuarios
        """
        return self.gestor_usuarios.obtener_usuarios()

    def obtener_restricciones(self, usuario_id: int) -> Optional[str]:
        """
        Obtiene las restricciones de un usuario específico
        """
        return self.gestor_usuarios.obtener_restricciones(usuario_id)

    def actualizar_restricciones(self, usuario_id: int, restricciones: str) -> bool:
        """
        Actualiza las restricciones de un usuario
        """
        return self.gestor_usuarios.actualizar_restricciones(usuario_id, restricciones)

    # Métodos para gestión de inventario
    def obtener_inventario(self) -> List[Dict]:
        """
        Obtiene el inventario completo
        """
        return self.gestor_inventario.obtener_inventario_completo()

    def obtener_productos_bajos(self) -> List[Dict]:
        """
        Obtiene los productos que están por debajo de su cantidad mínima
        """
        return self.gestor_inventario.obtener_productos_bajos()

    def agregar_alimento(self, nombre: str, cantidad: float, unidad: str, cantidad_minima: float) -> bool:
        """
        Agrega un nuevo alimento al inventario
        """
        return self.gestor_inventario.agregar_alimento(nombre, cantidad, unidad, cantidad_minima)

    def restar_cantidad(self, nombre: str, cantidad_a_restar: float) -> bool:
        """
        Disminuye la cantidad de un producto existente
        """
        return self.gestor_inventario.restar_cantidad(nombre, cantidad_a_restar)
    
    def agregar_cantidad(self, nombre: str, cantidad_a_sumar: float) -> bool:
        """
        Aumenta la cantidad de un producto existente
        """
        return self.gestor_inventario.agregar_cantidad(nombre, cantidad_a_sumar)
    
    def descontar_alimento(self, ingredientes):
        """
        Descuenta los productos del inventario proporcionados en el menú.
        """
        for ingrediente in ingredientes:
            print(f"- {ingrediente['nombre']}: {ingrediente['cantidad']} {ingrediente['unidad']}")
            
            # Descontar del inventario
            try:
                self.gestor_inventario.descontar_alimento(
                    ingrediente['nombre'],
                    ingrediente['cantidad']
                )
                print(f"  ✓ Descontado correctamente del inventario")
            except Exception as e:
                print(f"  ✗ Error al descontar del inventario: {e}")
    
    # Métodos para generación de menú
    def generar_menu(self, usuario_id: int) -> Optional[str]:
        """
        Genera un menú personalizado para un usuario
        """
        return self.generador_menu.generar_menu(usuario_id)

    # Métodos de utilidad
    def verificar_inventario(self) -> Dict:
        """
        Verifica el estado del inventario y retorna un resumen
        """
        inventario = self.obtener_inventario()
        productos_bajos = self.obtener_productos_bajos()
        
        return {
            'total_productos': len(inventario),
            'productos_bajos': len(productos_bajos),
            'detalle_productos_bajos': productos_bajos
        }

    def obtener_estado_general(self) -> Dict:
        """
        Obtiene un resumen general del estado de la casa inteligente
        """
        usuarios = self.obtener_usuarios()
        inventario = self.verificar_inventario()
        
        return {
            'total_usuarios': len(usuarios),
            'usuarios': usuarios,
            'inventario': inventario
        }
    
    # Métodos para notificaciones
    def obtener_notificaciones(self) -> List[Dict]:
        """
        Obtiene todas las notificaciones
        """
        return self.gestor_notificaciones.obtener_notificaciones()
    
    def obtener_notificaciones_persona(self, persona: str) -> List[Dict]:
        """
        Obtiene todas las notificaciones de una persona
        """
        return self.gestor_notificaciones.obtener_notificaciones_persona(persona)
    
    def agregar_notificacion(self, descripcion_corta: str, descripcion_larga: str, persona: str) -> bool:
        """
        Agrega una nueva notificación a la base de datos
        """
        return self.gestor_notificaciones.agregar_notificacion(descripcion_corta,descripcion_larga,persona)