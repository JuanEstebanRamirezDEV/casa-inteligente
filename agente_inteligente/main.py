# EJEMPLO DE USO DEL CONTROLADOR
from controlador import CasaInteligenteController
from gestor_bd import GestorUsuarios, GestorInventario, GestorNotificaciones
from generador_menu import GeneradorMenu

def main():
    # Crear instancias
    gestor_usuarios = GestorUsuarios()
    gestor_inventario = GestorInventario()
    gestor_notificaciones = GestorNotificaciones()
    generador_menu = GeneradorMenu(
        # Aquí va la API KEY
        gestor_usuarios,
        gestor_inventario
    )
    
    # Crear controlador
    controlador = CasaInteligenteController(
        gestor_usuarios,
        gestor_inventario,
        generador_menu,
        gestor_notificaciones
    )
    
    # El generador de menú devuelve el menú y los ingredientes con sus cantidades
    menu, ingredientes = controlador.generar_menu(1) # Para Adrián
    
    # Descontar ingredientes del menú generado
    controlador.descontar_alimento(ingredientes)

if __name__ == "__main__":
    main()