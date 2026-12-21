from datetime import datetime
from database import conectar
from modelo import Comprobante

class VentasDAO:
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
            return [f for f in filas if nombre in f[3].lower or nombre in f[0].lower()]
        actual = datetime.now().strftime("%d/%m/%y")
        return [f for f in filas if f[1].startswith(actual)]
    
    def obtener(self, codigo):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT codigo, fecha, comprobante, cliente_codigo, cliente_nombre, metodo_pago,"
            "total FROM ventas WHERE codigo = ?", (codigo,)
        )
        venta = cursor.fetchone()
        if venta is None:
            conexion.close()
            return None
        cursor.execute(
            "SELECT producto_codigo, producto_nombre, cantidad, precio_unitario, subtotal"
            "FROM detalle_venta WHERE venta_codigo = ? ORDER BY id", (codigo,)
        )
        detalles = cursor.fetchall()
        conexion.close()
        return venta, detalles

    def contador_boleta(self, codigo):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM ventas")
        numero = cursor.fetchone()[0]
        conexion.close()
        return numero

    def eliminar(self, codigo):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM detalle_venta WHERE venta_codigo = ?", (codigo,))
        cursor.execute("DELETE FROM ventas WHERE codigo = ?", (codigo,))
        conexion.commit()
        conexion.close()

    def actualizar(self, codig):
        conexion = conectar()
        cursor = conexion.cursor()
        conexion.commit()
        conexion.close()

#{}[]