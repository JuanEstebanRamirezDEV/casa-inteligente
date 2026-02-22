from gestor_bd import GestorInventario, GestorUsuarios

# Crear instancias de los gestores
gestor_usuarios = GestorUsuarios()
gestor_inventario = GestorInventario()

# Actualizar restricciones de un usuario
gestor_usuarios.actualizar_restricciones(1, "vegetariano, perder peso")
gestor_usuarios.actualizar_restricciones(2, "aumentar peso, sin lactosa")
gestor_usuarios.actualizar_restricciones(3, "alergia camarones, aumentar peso")
gestor_usuarios.actualizar_restricciones(4, "sin carne de cerdo, bajar de peso")
gestor_usuarios.actualizar_restricciones(5, "sin lactosa, aumentar peso")
gestor_usuarios.actualizar_restricciones(6, "vegetariano")
gestor_usuarios.actualizar_restricciones(7, "sin lactosa, sin carne de cerdo")

# Agregar un nuevo alimento Nombre | Cantidad | Unidad | Cantidad_Mínima
gestor_inventario.agregar_alimento("pollo", 2.0, "kg", 0.5)
gestor_inventario.agregar_alimento("carne de res", 0.5, "kg", 1.0)
gestor_inventario.agregar_alimento("bistec", 1.0, "kg", 0.5)
gestor_inventario.agregar_alimento("chorizo", 0.2, "kg", 0.5)
gestor_inventario.agregar_alimento("pescado", 1.0, "kg", 0.5)
gestor_inventario.agregar_alimento("huevo", 1.0, "kg", 2.0)

gestor_inventario.agregar_alimento("frijol", 2.0, "kg", 3.0)
gestor_inventario.agregar_alimento("arroz", 1.0, "kg", 2.0)
gestor_inventario.agregar_alimento("tortillas", 1.0, "kg", 2.0)

gestor_inventario.agregar_alimento("leche", 3.0, "lts", 2.0)
gestor_inventario.agregar_alimento("queso", 0.3, "kg", 0.1)
gestor_inventario.agregar_alimento("crema", 0.5, "lts", 1.0)

gestor_inventario.agregar_alimento("aceite de girasol", 3.0, "lts", 5.0)
gestor_inventario.agregar_alimento("azucar", 1.0, "kg", 0.5)
gestor_inventario.agregar_alimento("sal", 1.0, "kg", 0.8)

gestor_inventario.agregar_alimento("manzana", 1.0, "kg", 0.5)
gestor_inventario.agregar_alimento("platano", 0.1, "kg", 0.5)

gestor_inventario.agregar_alimento("zanahoria", 1.0, "kg", 1.0)
gestor_inventario.agregar_alimento("papas", 1.0, "kg", 2.0)
gestor_inventario.agregar_alimento("jitomate", 1.0, "kg", 2.5)
gestor_inventario.agregar_alimento("tomate", 1.0, "kg", 0.5)
gestor_inventario.agregar_alimento("cebolla", 1.0, "kg", 0.5)