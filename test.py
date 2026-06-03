import productos_db as db

# 1. Crear 5 productos
db.crear_producto("Laptop", "Tecnología", 10, 2500)
db.crear_producto("Mouse", "Tecnología", 0, 50)
db.crear_producto("Teclado", "Tecnología", 5, 120)
db.crear_producto("Monitor", "Tecnología", 2, 800)
db.crear_producto("USB", "Accesorios", 0, 20)

# 2. Consultar producto
print(db.obtener_producto(1))

# 3. Actualizar cantidad
db.actualizar_cantidad(1, 15)

# 4. Eliminar producto
db.eliminar_producto(5)

# 5. Listar todos
print(db.listar_productos())

# 6. Valor inventario
print(db.valor_inventario())

# 7. Agotados
print(db.productos_agotados())

# 8. Más costoso
print(db.producto_mas_costoso())

# 9. Estadísticas
print(db.estadisticas_inventario())