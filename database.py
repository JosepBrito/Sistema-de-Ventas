import sqlite3
def conectar():
    conexion = sqlite3.connect("sico.db")
    return conexion

def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS productos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT NOT NULL,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        stock INTEGER NOT NULL
    )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS ventas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT NOT NULL,

    )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS detalle_venta(
        
    )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS devoluciones(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
    ))""")
    conexion.commit()
    conexion.close()