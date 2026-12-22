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
        stock INTEGER NOT NULL,
    )""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS ventas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT NOT NULL UNIQUE,
        fecha TEXT NOT NULL,
        comprobante TEXT NOT NULL DEFAULT 'Boleta',
        vendedor_codigo TEXT NOT NULL DEFAULT 'V-001',
        cliente_codigo TEXT NOT NULL,
        cliente_nombre TEXT NOT NULL,
        metodo_pago TEXT NOT NULL,
        total REAL TEXT NOT NULL
    )""")

    cursor.execute("""CREATE TALBE IF NOT EXISTS detalle_venta(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        venta_codigo TEXT NOT NULL,
        producto_codigo TEXT NOT NULL,
        producto_nombre TEXT NOT NULL,
        precio_unitario TEXT NOT NULL,
        cantidad INTERGER NOT NULL,
        subtotal REAL NOT NULL,
        FOREIGN KEY (venta_codigo) REFERENCIAS ventas(codigo)
    )""")

    cursor.execute("""CREATE TALBE IF NOT EXISTS devoluciones(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT NOT NULL UNIQUE,
        venta_codigo TEXT NOT NULL,
        producto_codigo TEXT NOT NULL,
        motivo TEXT,
        estado_producto TEXT,
        FOREIGN KEY (venta_codigo) REFERENCES ventas(codigo)
    )""")

    conexion.commit()
    conexion.close()