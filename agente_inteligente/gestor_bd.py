from typing import List, Dict, Optional
import sqlite3
from sqlite3 import Error

class GestorUsuarios:
    def __init__(self, db_file: str = 'casa_inteligente.db'):
        self.db_file = db_file

    def _crear_conexion(self):
        try:
            return sqlite3.connect(self.db_file)
        except Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            return None

    def actualizar_restricciones(self, usuario_id: int, restricciones: str) -> bool:
        """
        Actualiza las restricciones de un usuario
        """
        conn = self._crear_conexion()
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    UPDATE usuarios 
                    SET restricciones = ? 
                    WHERE id = ?
                ''', (restricciones, usuario_id))
                conn.commit()
                return True
            except Error as e:
                print(f"Error al actualizar restricciones: {e}")
                return False
            finally:
                conn.close()
        return False

    def obtener_usuarios(self) -> List[Dict]:
        """
        Obtiene la lista de todos los usuarios con sus restricciones
        """
        conn = self._crear_conexion()
        usuarios = []
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('SELECT id, nombre, restricciones FROM usuarios')
                for row in cursor.fetchall():
                    usuarios.append({
                        'id': row[0],
                        'nombre': row[1],
                        'restricciones': row[2]
                    })
            except Error as e:
                print(f"Error al obtener usuarios: {e}")
            finally:
                conn.close()
        return usuarios
    
    def obtener_restricciones(self, usuario_id: int) -> Optional[str]:
        """
        Obtiene las restricciones de un usuario específico
        
        Args:
            usuario_id (int): ID del usuario
            
        Returns:
            Optional[str]: Las restricciones del usuario o None si no se encuentra
        """
        conn = self._crear_conexion()
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT restricciones 
                    FROM usuarios 
                    WHERE id = ?
                ''', (usuario_id,))
                
                resultado = cursor.fetchone()
                return resultado[0] if resultado else None
                
            except Error as e:
                print(f"Error al obtener restricciones: {e}")
                return None
            finally:
                conn.close()
        return None

class GestorInventario:
    def __init__(self, db_file: str = 'casa_inteligente.db'):
        self.db_file = db_file

    def _crear_conexion(self):
        try:
            return sqlite3.connect(self.db_file)
        except Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            return None

    def agregar_alimento(self, nombre: str, cantidad: float, unidad: str, cantidad_minima: float) -> bool:
        """
        Agrega un nuevo alimento al inventario
        """
        conn = self._crear_conexion()
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO inventario (nombre, cantidad, unidad, cantidad_minima)
                    VALUES (?, ?, ?, ?)
                ''', (nombre, cantidad, unidad, cantidad_minima))
                conn.commit()
                return True
            except Error as e:
                print(f"Error al agregar alimento: {e}")
                return False
            finally:
                conn.close()
        return False
    
    def agregar_cantidad(self, nombre: str, cantidad_a_sumar: float) -> bool:
        """
        Actualiza la cantidad de un producto sumando la cantidad
        
        Args:
            nombre (str): Nombre del producto a actualizar
            cantidad_a_sumar (float): Cantidad a sumar del inventario
        
        Returns:
            bool: True si la actualización fue exitosa, False en caso contrario
        """
        conn = self._crear_conexion()
        if conn is not None:
            try:
                cursor = conn.cursor()
                
                # Primero verificamos la cantidad actual y mínima
                cursor.execute('''
                    SELECT cantidad
                    FROM inventario 
                    WHERE LOWER(nombre) = LOWER(?)
                ''', (nombre,))
                
                resultado = cursor.fetchone()
                if not resultado:
                    print(f"Producto '{nombre}' no encontrado en el inventario")
                    return False
                    
                cantidad_actual = resultado[0]
                nueva_cantidad = cantidad_actual + cantidad_a_sumar
                
                # Actualizar la cantidad
                cursor.execute('''
                    UPDATE inventario 
                    SET cantidad = ?
                    WHERE LOWER(nombre) = LOWER(?)
                ''', (nueva_cantidad, nombre))
                
                conn.commit()
                print(f"Inventario actualizado: {nombre} = {nueva_cantidad}")
                return True
                
            except Error as e:
                print(f"Error al actualizar cantidad: {e}")
                return False
            finally:
                conn.close()
        return False

    def restar_cantidad(self, nombre: str, cantidad_a_restar: float) -> bool:
        """
        Actualiza la cantidad de un producto restando la cantidad utilizada
        
        Args:
            nombre (str): Nombre del producto a actualizar
            cantidad_a_restar (float): Cantidad a restar del inventario
        
        Returns:
            bool: True si la actualización fue exitosa, False en caso contrario
        """
        conn = self._crear_conexion()
        if conn is not None:
            try:
                cursor = conn.cursor()
                
                # Primero verificamos la cantidad actual y mínima
                cursor.execute('''
                    SELECT cantidad, cantidad_minima 
                    FROM inventario 
                    WHERE LOWER(nombre) = LOWER(?)
                ''', (nombre,))
                
                resultado = cursor.fetchone()
                if not resultado:
                    print(f"Producto '{nombre}' no encontrado en el inventario")
                    return False
                    
                cantidad_actual, cantidad_minima = resultado
                nueva_cantidad = cantidad_actual - cantidad_a_restar
                
                # Verificar que no bajemos del mínimo
                if nueva_cantidad < 0:
                    print(f"No se puede actualizar '{nombre}': la cantidad resultante ({nueva_cantidad}) sería menor al mínimo requerido ({cantidad_minima})")
                    return False
                    
                # Verificar que no sea negativa
                if nueva_cantidad < 0:
                    print(f"No se puede actualizar '{nombre}': no hay suficiente cantidad en inventario")
                    return False
                
                # Actualizar la cantidad
                cursor.execute('''
                    UPDATE inventario 
                    SET cantidad = ?
                    WHERE LOWER(nombre) = LOWER(?)
                ''', (nueva_cantidad, nombre))
                
                conn.commit()
                print(f"Inventario actualizado: {nombre} = {nueva_cantidad}")
                return True
                
            except Error as e:
                print(f"Error al actualizar cantidad: {e}")
                return False
            finally:
                conn.close()
        return False
    
    def descontar_alimento(self, nombre: str, cantidad: float) -> bool:
        """
        Descuenta una cantidad específica de un alimento del inventario
        
        Args:
            nombre (str): Nombre exacto del alimento como está en la base de datos
            cantidad (float): Cantidad a descontar en las unidades de la base de datos (kg o lts)
            
        Returns:
            bool: True si se realizó el descuento correctamente, False si hubo error
            
        Raises:
            ValueError: Si la cantidad es negativa o mayor que el inventario disponible
            Exception: Si el alimento no existe o hay error en la base de datos
        """
        conn = self._crear_conexion()
        if conn is None:
            print("Error: No se pudo conectar a la base de datos")
            return False
            
        try:
            cursor = conn.cursor()
            
            # Validar que la cantidad sea positiva
            if cantidad <= 0:
                raise ValueError(f"La cantidad a descontar debe ser positiva. Recibido: {cantidad}")
            
            # Verificar que el alimento existe y obtener cantidad actual
            cursor.execute("""
                SELECT cantidad, cantidad_minima, unidad 
                FROM inventario 
                WHERE nombre = ?
            """, (nombre,))
            
            resultado = cursor.fetchone()
            if not resultado:
                raise Exception(f"El alimento '{nombre}' no existe en el inventario")
            
            cantidad_actual, cantidad_minima, unidad = resultado
            
            # Verificar que hay suficiente cantidad
            if cantidad > cantidad_actual:
                raise ValueError(
                    f"No hay suficiente {nombre} en inventario. "
                    f"Solicitado: {cantidad} {unidad}, Disponible: {cantidad_actual} {unidad}"
                )
            
            # Calcular nueva cantidad
            nueva_cantidad = cantidad_actual - cantidad
            
            # Actualizar el inventario
            cursor.execute("""
                UPDATE inventario 
                SET cantidad = ? 
                WHERE nombre = ?
            """, (nueva_cantidad, nombre))
            
            # Verificar si se llegó al mínimo
            if nueva_cantidad <= cantidad_minima:
                print(f"⚠️ ADVERTENCIA: {nombre} ha alcanzado o está por debajo de su cantidad mínima. "
                    f"Actual: {nueva_cantidad} {unidad}, Mínimo: {cantidad_minima} {unidad}")
            
            # Guardar cambios
            conn.commit()
            
            print(f"✓ Se descontaron {cantidad} {unidad} de {nombre}. "
                f"Nueva cantidad: {nueva_cantidad} {unidad}")
            
            return True
            
        except ValueError as e:
            # Errores de validación (cantidad negativa o insuficiente)
            print(f"Error de validación: {str(e)}")
            return False
            
        except Exception as e:
            # Otros errores (base de datos, etc.)
            print(f"Error al descontar alimento: {str(e)}")
            conn.rollback()  # Deshacer cambios en caso de error
            return False
            
        finally:
            conn.close()  # Aseguramos que la conexión se cierre siempre
        
    def obtener_inventario_completo(self) -> List[Dict]:
        """
        Obtiene todos los productos en el inventario
        """
        conn = self._crear_conexion()
        productos = []
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT id, nombre, cantidad, unidad, cantidad_minima 
                    FROM inventario
                ''')
                for row in cursor.fetchall():
                    productos.append({
                        'id': row[0],
                        'nombre': row[1],
                        'cantidad': row[2],
                        'unidad': row[3],
                        'cantidad_minima': row[4]
                    })
            except Error as e:
                print(f"Error al obtener inventario: {e}")
            finally:
                conn.close()
        return productos
    
    def obtener_inventario_disponible(self) -> List[Dict]:
        """
        Obtiene los productos disponibles
        """
        conn = self._crear_conexion()
        productos = []
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT id, nombre, cantidad, unidad, cantidad_minima 
                    FROM inventario WHERE cantidad > 0
                ''')
                for row in cursor.fetchall():
                    productos.append({
                        'id': row[0],
                        'nombre': row[1],
                        'cantidad': row[2],
                        'unidad': row[3],
                        'cantidad_minima': row[4]
                    })
            except Error as e:
                print(f"Error al obtener inventario: {e}")
            finally:
                conn.close()
        return productos

    def obtener_productos_bajos(self) -> List[Dict]:
        """
        Obtiene los productos que están por debajo de su cantidad mínima
        """
        conn = self._crear_conexion()
        productos = []
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT id, nombre, cantidad, unidad, cantidad_minima 
                    FROM inventario 
                    WHERE cantidad < cantidad_minima
                ''')
                for row in cursor.fetchall():
                    productos.append({
                        'id': row[0],
                        'nombre': row[1],
                        'cantidad': row[2],
                        'unidad': row[3],
                        'cantidad_minima': row[4]
                    })
            except Error as e:
                print(f"Error al obtener productos bajos: {e}")
            finally:
                conn.close()
        return productos

class GestorNotificaciones:
    def __init__(self, db_file: str = 'casa_inteligente.db'):
        self.db_file = db_file

    def _crear_conexion(self):
        try:
            return sqlite3.connect(self.db_file)
        except Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            return None
        
    def agregar_notificacion(self, descripcion_corta: str, descripcion_larga: str, persona: str) -> bool:
        """
        Agrega una nueva notificación a la base de datos
        """
        conn = self._crear_conexion()
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO notificaciones (descripcion_corta, descripcion_larga, persona)
                    VALUES (?, ?, ?)
                ''', (descripcion_corta, descripcion_larga, persona))
                conn.commit()
                return True
            except Error as e:
                print(f"Error al agregar alimento: {e}")
                return False
            finally:
                conn.close()
        return False
    
    def obtener_notificaciones(self) -> List[Dict]:
        """
        Obtiene todos las notificaciones
        """
        conn = self._crear_conexion()
        notificaciones = []
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT descripcion_corta, descripcion_larga, persona FROM notificaciones
                ''')
                for row in cursor.fetchall():
                    notificaciones.append({
                        'descripcion_corta': row[0],
                        'descripcion_larga': row[1],
                        'persona': row[2]
                    })
            except Error as e:
                print(f"Error al obtener las notificaciones: {e}")
            finally:
                conn.close()
        return notificaciones
    
    def obtener_notificaciones_persona(self, persona: str) -> List[Dict]:
        """
        Obtiene todas las notificaciones de una persona específica
        
        Args:
            persona (str): Nombre de la persona de quien se quieren obtener las notificaciones
            
        Returns:
            List[Dict]: Lista de diccionarios con las notificaciones de la persona
        """
        conn = self._crear_conexion()
        notificaciones = []
        if conn is not None:
            try:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT descripcion_corta, descripcion_larga, persona 
                    FROM notificaciones 
                    WHERE persona = ?
                ''', (persona,))
                
                for row in cursor.fetchall():
                    notificaciones.append({
                        'descripcion_corta': row[0],
                        'descripcion_larga': row[1],
                        'persona': row[2]
                    })
            except Error as e:
                print(f"Error al obtener las notificaciones de la persona: {e}")
            finally:
                conn.close()
        return notificaciones
