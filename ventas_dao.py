from datetime import datetime
from database import conectar

class VentasDAO:

    def listar_productos(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT codigo, nombre, precio, stock FROM productos ORDER BY codigo"
        )
        filas = cursor.fetchall()
        conexion.close()
        return filas

    def guardar_producto(self, producto):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO productos (codigo, nombre, precio, stock) VALUES (?,?,?,?)",
            (producto.codigo, producto.nombre, producto.precio, producto.stock)
        )
        conexion.commit()
        conexion.close()


    def registrar(self, venta, comprobante="Boleta"):
        conexion = conectar()
        cursor = conexion.cursor()
        vendedor = getattr(venta.vendedor, "codigo","V-001")
        cursor.execute(
            "INSERT INTO ventas (codigo, fecha, comprobante, vendedor_codigo,"
            "cliente_codigo, cliente_nombre, metodo_pago, total) VALUES (?,?,?,?,?,?,?,?)",
            (venta.codigo, venta.fecha, comprobante, vendedor, venta.cliente.codigo, venta.cliente.nombre,
            venta.metodo_pago, venta.total)
        )
        for d in venta.detalles:
            cursor.execute(
                "INSERT INTO detalle_venta (venta_codigo, producto_codigo, producto_nombre, precio_unitario,"
                "cantidad, subtotal) VALUES (?,?,?,?,?,?)",
                (venta.codigo, d.producto.codigo, d.producto.nombre, d.producto.precio, d.cantidad,
                d.subtotal)
            )
            cursor.execute(
                "UPDATE productos SET stock = stock - ? WHERE codigo = ?",
                (d.cantidad, d.producto.codigo)
            )
        conexion.commit()
        conexion.close()

    def listar(self, nombre=""):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT codigo, fecha, comprobante, cliente_nombre, total FROM ventas ORDER BY id DESC"
        )
        filas = cursor.fetchall()
        conexion.close()
        
        nombre = nombre.strip().lower()
        if nombre:
            return [f for f in filas if nombre in f[3].lower() or nombre in f[0].lower()]
        actual = datetime.now().strftime("%d/%m/%Y")
        return [f for f in filas if f[1].startswith(actual)]
    
    def obtener_todas_ventas(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT codigo, fecha, comprobante, vendedor_codigo, cliente_codigo,"
            " cliente_nombre, metodo_pago, total FROM ventas ORDER BY id"
        )
        filas = cursor.fetchall()
        conexion.close()
        return filas

    def obtener_detalles(self,codigo):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT producto_codigo, producto_nombre, cantidad, precio_unitario, subtotal"
            " FROM detalle_venta WHERE venta_codigo = ? ORDER BY id", (codigo,)
        )
        filas = cursor.fetchall()
        conexion.close()
        return filas

    def obtener(self, codigo):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT codigo, fecha, comprobante, cliente_codigo, cliente_nombre, metodo_pago,"
            " total FROM ventas WHERE codigo = ?", (codigo,)
        )
        venta = cursor.fetchone()
        if venta is None:
            conexion.close()
            return None
        cursor.execute(
            "SELECT producto_codigo, producto_nombre, cantidad, precio_unitario, subtotal"
            " FROM detalle_venta WHERE venta_codigo = ? ORDER BY id", (codigo,)
        )
        detalles = cursor.fetchall()
        conexion.close()
        return venta, detalles

    def contador_boleta(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM ventas")
        numero = cursor.fetchone()[0]
        conexion.close()
        return numero

    def contador_devolucion(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM devoluciones")
        numero = cursor.fetchone()[0]
        conexion.close()
        return numero

    def eliminar(self, codigo):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM devoluciones WHERE venta_codigo = ?", (codigo,))
        cursor.execute("DELETE FROM detalle_venta WHERE venta_codigo = ?", (codigo,))
        cursor.execute("DELETE FROM ventas WHERE codigo = ?", (codigo,))
        conexion.commit()
        conexion.close()

    def actualizar(self, codigo, comprobante):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE ventas SET comprobante = ? WHERE codigo = ?",
            (comprobante, codigo)
        )
        conexion.commit()
        conexion.close()

    def registrar_devolucion(self, dev):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO devoluciones (codigo, venta_codigo, producto_codigo, cantidad,"
            "fecha, motivo, estado_producto) VALUES (?,?,?,?,?,?,?)",
            (dev.codigo, dev.venta.codigo, dev.producto.codigo, dev.cantidad,
            dev.fecha, dev.motivo, dev.estado_producto)
        )
        if dev.estado_producto == "Bueno":
            cursor.execute(
                "UPDATE productos SET stock = stock + ? WHERE codigo = ?",
                (dev.cantidad, dev.producto.codigo)
            )
        conexion.commit()
        conexion.close()

    def listar_devolucion(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT codigo, venta_codigo, producto_codigo, cantidad, fecha, motivo, estado_producto"
            " FROM devoluciones ORDER BY id DESC"
        )
        filas = cursor.fetchall()
        conexion.close()
        return filas
#{}[]