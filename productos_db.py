import sqlite3
from database import DB_NAME

def get_connection():
    return sqlite3.connect(DB_NAME)

# 1. Crear producto
def crear_producto(nombre, categoria, cantidad, precio):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO productos (nombre, categoria, cantidad, precio)
        VALUES (?, ?, ?, ?)
    """, (nombre, categoria, cantidad, precio))

    conn.commit()
    conn.close()
    return "Producto creado correctamente"

# 2. Consultar por ID
def obtener_producto(id_producto):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos WHERE id = ?", (id_producto,))
    producto = cursor.fetchone()

    conn.close()
    return producto

# 3. Actualizar cantidad
def actualizar_cantidad(id_producto, nueva_cantidad):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE productos
        SET cantidad = ?
        WHERE id = ?
    """, (nueva_cantidad, id_producto))

    conn.commit()
    conn.close()
    return "Cantidad actualizada"

# 4. Eliminar producto
def eliminar_producto(id_producto):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))

    conn.commit()
    conn.close()
    return "Producto eliminado"

# 5. Listar todos
def listar_productos():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos")
    data = cursor.fetchall()

    conn.close()
    return data

# 6. Inventario total
def valor_inventario():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(cantidad * precio) FROM productos")
    total = cursor.fetchone()[0]

    conn.close()
    return total if total else 0

# 7. Productos agotados
def productos_agotados():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos WHERE cantidad = 0")
    data = cursor.fetchall()

    conn.close()
    return data

# 8. Producto más costoso
def producto_mas_costoso():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos ORDER BY precio DESC LIMIT 1")
    data = cursor.fetchone()

    conn.close()
    return data

def estadisticas_inventario():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            COUNT(*),
            AVG(cantidad),
            AVG(precio),
            SUM(cantidad * precio)
        FROM productos
    """)

    data = cursor.fetchone()
    conn.close()

    return {
        "total_productos": data[0],
        "promedio_cantidad": data[1],
        "promedio_precio": data[2],
        "valor_total": data[3] if data[3] else 0
    }