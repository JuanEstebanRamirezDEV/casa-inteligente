import sqlite3
from sqlite3 import Error

def crear_conexion():
    try:
        conn = sqlite3.connect('casa_inteligente.db')
        return conn
    except Error as e:
        print(f"Error al conectar a SQLite: {e}")
        return None

def inicializar_db():
    conn = crear_conexion()
    if conn is not None:
        try:
            cursor = conn.cursor()
            
            # Crear tabla de usuarios con restricciones integrada
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    restricciones TEXT
                )
            ''')
            
            # Crear tabla de inventario simplificada
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS inventario (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    cantidad REAL NOT NULL,
                    unidad TEXT NOT NULL,
                    cantidad_minima REAL NOT NULL
                )
            ''')
            
            # Crear tabla de notificaciones
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS notificaciones (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    descripcion_corta TEXT NOT NULL,
                    descripcion_larga TEXT NOT NULL,
                    persona TEXT NOT NULL
                )
            ''')
            
            # Insertar miembros de la familia por defecto
            miembros_familia = [
                ("Adrian", ""),
                ("Daniel", ""),
                ("Eduardo", ""),
                ("Esteban", ""),
                ("Irving", ""),
                ("Oscar", ""),
                ("Yolanda", "")
            ]
            
            # Verificar si ya existen usuarios para evitar duplicados
            cursor.execute("SELECT COUNT(*) FROM usuarios")
            count = cursor.fetchone()[0]
            
            if count == 0:
                cursor.executemany('''
                    INSERT INTO usuarios (nombre, restricciones)
                    VALUES (?, ?)
                ''', miembros_familia)
            
            conn.commit()
            print("Base de datos inicializada exitosamente")
            
        except Error as e:
            print(f"Error al crear las tablas: {e}")
        finally:
            conn.close()

if __name__ == "__main__":
    inicializar_db()