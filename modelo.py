from datetime import datetime
import random
from database import crear_tabla
from ventas_dao import VentasDAO

from database import crear_tabla
from ventas_dao import VentasDAO

class Cliente:
    def __init__(self, codigo:str, nombre:str):
        self.codigo= codigo
        self.nombre= nombre

class Vendedor:
    def __init__(self, codigo:str, nombre:str):
        self.codigo= codigo
        self.nombre= nombre

class Producto:
    def __init__(self, codigo: str, nombre:str, precio:float, stock:int):
        self.codigo= codigo
        self.nombre = nombre
        self.__precio = precio # Encapsulamiento para proteger esta dato
        self.stock = stock

    def obtener_precio(self):
        return self.__precio

    @property
    def precio(self):
        return self.__precio

class DetalleVenta:
    def __init__(self, producto:Producto, cantidad: int):
        self.producto = producto
        self.cantidad = cantidad
        self.subtotal = producto.obtener_precio() * cantidad

class Venta:
    def __init__(self, codigo:str, fecha:str, cliente: Cliente, metodo_pago: str = ""):
        self.codigo= codigo
        self.fecha = fecha
        self.cliente = cliente
        self.vendedor = Vendedor("V001", "Vendedor Principal")
        self.metodo_pago = metodo_pago
        self.detalles = []
        self.total = 0.0

    def agregar_detalle(self, producto: Producto, cantidad: int):
        if producto.stock >= cantidad:
            producto.stock -= cantidad
            detalle = DetalleVenta(producto, cantidad)
            self.detalles.append(detalle)
            self.total += detalle.subtotal
        else:
            raise ValueError(f"Stock insuficiente para el producto: {producto.nombre}")

class Comprobante:
    def __init__(self,numero:str, tipo:str, venta:Venta):
        self.numero=numero
        self.tipo= tipo
        self.venta= venta
        
    def generar_ticket(self, detalle_pago: str="")->str:
        lineas = [
            "="*50,
            f"              {self.tipo.upper()}",
            f"                Cod. Venta: {self.venta.codigo}",
            "="*50,
            f"Fecha     :{self.venta.fecha}",
            f"Cliente  :{self.venta.cliente.nombre} (Cod: {self.venta.cliente.codigo})",
            f"Vendedor  :{self.venta.vendedor.nombre}",
            "-"*50,
            f"{'Cant.':<6}{'Producto':<22}{'P.Unit':<9}{'SubTotal':<8}",
            "-"*50,
        ]
        for det in self.venta.detalles:
            lineas.append(
                f"{det.cantidad:<6}{det.producto.nombre[:20]:<22}S/.{det.producto.obtener_precio():<6.2f} S/.{det.subtotal:<6.2f}"
            )
        lineas.append("-" * 50)
        lineas.append(f"Subtotal Venta: S/. {self.venta.total:.2f}")
        lineas.append(f"Metodo de Pago: {self.venta.metodo_pago}")
        lineas.append("-"*50)
        if detalle_pago:
            lineas.append("DETALLE DE LA TRANSACCIÓN:")
            for p_linea in detalle_pago.splitlines():
                lineas.append(f"{p_linea}")
            lineas.append("-"*50)
        return "\n".join(lineas)

class Devolucion:
    def __init__(self, venta: Venta, producto: Producto, cantidad: int, fecha: str, motivo: str, estado_producto: str, codigo: str = ""):
        self.codigo = codigo
        self.venta = venta
        self.producto = producto
        self.cantidad = cantidad
        self.fecha = fecha
        self.motivo = motivo
        self.estado_producto = estado_producto
        
class MetodoPago:
    def __init__(self, nombre: str):
        self.nombre= nombre
    
    def procesar_pago(self,monto: float)->str:
        return f"Pago de S/.{monto:.2f} procesando con {self.nombre}."

class PagoEfectivo(MetodoPago):
    def __init__(self):
        super().__init__("Efectivo")
        
    def procesar_pago(self, monto: float)-> str:
        descuento= monto * 0.05
        total_final= monto - descuento
        return (
            f"=== PAGO EN EFECTIVO ===\n"
            f"Monto Original: S/. {monto:.2f}\n"
            f"Descuento Efectivo: S/. {descuento:.2f}\n"
            f"Total final a Pagar: S/. {total_final:.2f}\n"
            f"¡Pago en efectivo procesando con exito en caja!"
        )
class PagoTarjeta(MetodoPago):
    def __init__(self):
        super().__init__("Tarjeta de Credito")
        
    def procesar_pago(self, monto:float) ->str:
        comision= monto * 0.03
        total_final = monto + comision    
        return (
            f"=== PAGO CON TARJETA DE CREDITO ===\n"
            f"Monto Original: S/. {monto:.2f}\n"
            f"Comision Bancaria: S/. {comision:.2f}\n"
            f"Total Final a Pagar: S/. {total_final:.2f}\n\n"
            F"¡Transacción bancaria aprobada!"
        )    
class PagoTransferencia(MetodoPago):
    def __init__(self):
        super().__init__("Yape / Plin")
    
    def procesar_pago(self, monto: float) ->str:
        import random
        codigo_op= random.randint(100000, 999999)
        return (
            f"=== PAGO DIGITAL (YAPE / PLIN)===\n"
            f"Total a Pagar: S/. {monto:.2f}\n"
            f"Comision: S/.0.00 (Sin recargo)\n"
            f"Codigo de Operacion: #{codigo_op}\n\n"
            F"¡Transacción verificada correctamente!"
        )

class VentasModelo:

    def __init__(self):
        crear_tabla()
        self.dao = VentasDAO()
        self.productos = self.cargar_productos()
        self.carrito = []
        self.ventas = self.cargar_ventas()
        self.devoluciones = self.cargar_devoluciones()
        self.contador_ventas = self.dao.contador_boleta()

    def productos_iniciales(self):
        catalogo = {
            "P001": ("Mouse Inalámbrico", 18.90 , 60),
            "P002": ("Teclado RGB", 55.00, 25),
            "P003": ("Audífonos Gamer", 32.50, 40),
            "P004": ("Hub USB", 22.00, 35),
            "P005": ("Webcam HD", 48.00, 18),
            "P006": ("SSD 500GB", 75.00, 15),
            "P007": ("Cargador 65W", 28.00, 50),
            "P008": ("Cable HDMI", 12.50, 80),
            "P009": ("Soporte Laptop", 24.90, 22),
            "P010": ("Base Ventilador", 29.90, 20),
            "P011": ("Mousepad XL", 15.00, 45),
            "P012": ("Memoria USB 64GB", 16.50, 55),
            "P013": ("Disco Duro 1TB", 110.00, 12),
            "P014": ("Parlantes USB", 34.00, 30),
            "P015": ("Micrófono USB", 49.90, 18),
            "P016": ("Adaptador WiFi USB", 21.50, 40),
            "P017": ("Cable DisplayPort", 19.00, 35),
            "P018": ("Mochila Laptop 15.6", 65.00, 20),
            "P019": ("RAM DDR4 8GB", 68.00, 16),
            "P020": ("Funda Laptop 15.6", 26.00, 28)
        }
        return {cod: Producto(cod, nom, pre, stk) for cod, (nom, pre, stk) in catalogo.items()}


    def cargar_productos(self):
        for producto in self.productos_iniciales().values():
            self.dao.guardar_producto(producto)
        filas = self.dao.listar_productos()
        return {
            cod: Producto(cod, nom, pre, stk)
            for cod, nom, pre, stk in filas
        }

    def cargar_ventas(self):
        ventas = []
        for fila in self.dao.obtener_todas_ventas():
            codigo, fecha, comprobante, vendedor_codigo, cliente_codigo, cliente_nombre, metodo_pago, total = fila
            cliente = Cliente(cliente_codigo, cliente_nombre)
            venta = Venta(codigo, fecha, cliente, metodo_pago)
            venta.vendedor = Vendedor(vendedor_codigo, "Vendedor Principal")
            venta.total = total

            for prod_codigo, prod_nombre, cantidad, precio_unit, subtotal in self.dao.obtener_detalles(codigo):
                producto = self.productos.get(prod_codigo)
                if producto is None:
                    producto = Producto(prod_codigo, prod_nombre, precio_unit, 0)
                detalle = DetalleVenta(producto, cantidad)
                detalle.subtotal = subtotal
                venta.detalles.append(detalle)
            ventas.append(venta)
        return ventas

    def cargar_devoluciones(self):
        devoluciones = []
        for fila in self.dao.listar_devolucion():
            codigo, venta_codigo, producto_codigo, cantidad, fecha, motivo, estado_producto = fila
            venta = self.buscar_venta(venta_codigo)
            producto = self.productos.get(producto_codigo)
            if venta is not None and producto is not None:
                devoluciones.append(
                    Devolucion(venta, producto, cantidad, fecha, motivo, estado_producto, codigo)
                )
        return devoluciones

    def buscar_producto(self, nombre):
        for producto in self.productos.values():
            if producto.nombre == nombre:
                return producto
        return None

    def cantidad_carrito(self, producto):
        return sum(
            detalle.cantidad
            for detalle in self.carrito
            if detalle.producto.codigo == producto.codigo
        )

    def agregar_carrito(self, producto, cantidad):
        if producto is None:
            raise ValueError("Seleccione un producto")

        if cantidad <= 0:
            raise ValueError("Cantidad debe ser mayor a 0")

        disponible = producto.stock - self.cantidad_carrito(producto)
        if cantidad > disponible:
            raise ValueError(
                f"Solo quedan {disponible} unidades disponibles"
                f"de {producto.nombre}."
            )
        self.carrito.append(DetalleVenta(producto,cantidad))

    def total_carrito(self):
        return sum(detalle.subtotal for detalle in self.carrito)

    def obtener_productos(self, filtro=""):
        filtro = filtro.lower()
        return[
            producto for codigo, producto in self.productos.items()
            if filtro in producto.nombre.lower() or filtro in codigo.lower()
        ]

    def obtener_metodo_pago(self, opcion):
        if opcion == "Tarjeta":
            return PagoTarjeta()
        if opcion == "Transferencia":
            return PagoTransferencia()
        return PagoEfectivo()

    def finalizar_venta(self, nombre_cliente, opcion_pago):
        if not self.carrito:
            raise ValueError(
                "El carrito esta vacio. Agregue productos"
            )

        nombre_cliente = nombre_cliente.strip() or "Cliente General"
        codigo_cliente = f"CLI-{self.contador_ventas:03d}"
        cliente = Cliente(codigo_cliente, nombre_cliente)

        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        metodo = self.obtener_metodo_pago(opcion_pago)
        codigo_venta = f"V-{self.contador_ventas:03d}"

        nueva_venta = Venta(
            codigo=codigo_venta,
            fecha=fecha,
            cliente=cliente,
            metodo_pago=metodo.nombre
        )

        for detalle in self.carrito:
            nueva_venta.agregar_detalle(
                detalle.producto, detalle.cantidad
            )

        resultado_pago = metodo.procesar_pago(nueva_venta.total)
        numero_comprobante = f"V001-{self.contador_ventas:04d}"
        comprobante = Comprobante(
            numero_comprobante, "Boleta de Venta", nueva_venta
        )
        self.dao.registrar(nueva_venta, comprobante.tipo)
        self.ventas.append(nueva_venta)

        self.contador_ventas = self.dao.contador_boleta()
        self.carrito.clear()

        return nueva_venta, comprobante, resultado_pago

    def limpiar_carrito(self):
        self.carrito.clear()

    #-----Devoluciones-----
    def buscar_venta(self, codigo_venta):
        codigo = codigo_venta.strip().upper()
        return next((v for v in self.ventas if v.codigo.upper() == codigo), None)

    def cantidad_vendida(self, venta, codigo_producto):
        return sum(
            d.cantidad for d in venta.detalles
            if d.producto.codigo == codigo_producto
        )

    def cantidad_devoluciones(self, venta, codigo_producto):
        return sum(
            d.cantidad for d in self.devoluciones
            if d.venta is venta and d.producto.codigo == codigo_producto
        )

    def cantidad_disponible_devolucion(self, venta, codigo_producto):
        return (
            self.cantidad_vendida(venta, codigo_producto)
            - self.cantidad_devoluciones(venta, codigo_producto)
        )

    def productos_devolubles(self, venta):
        #Productos de la venta que aun tienen unidades por devolver.
        productos = []
        for detalle in venta.detalles:
            producto = detalle.producto
            if producto in productos:
                continue
            if self.cantidad_disponible_devolucion(venta, producto.codigo) > 0:
                productos.append(producto)
        return productos

    def registrar_devolucion(self, codigo_venta, codigo_producto, cantidad,
                             motivo="Cambio / Devolucion", estado_producto="Bueno"):
        if cantidad <= 0:
            raise ValueError("Cantidad debe ser mayor a 0")
        if estado_producto not in ("Bueno", "Dañado"):
            raise ValueError("Estado del producto debe ser Bueno o Dañado")

        venta = self.buscar_venta(codigo_venta)
        if venta is None:
            raise ValueError(f"No existe la venta de codigo {codigo_venta}")

        producto = self.productos.get(codigo_producto)
        if producto is None:
            raise ValueError(f"Producto no encontrado")

        vendida = self.cantidad_vendida(venta, codigo_producto)
        if vendida == 0:
            raise ValueError(
                f"El producto {producto.nombre} no fue vendido en la venta {codigo_venta}"
            )

        disponible = self.cantidad_disponible_devolucion(venta, codigo_producto)
        if disponible <= 0:
            raise ValueError(
                f"Ya se devolvieron todas las unidades de {producto.nombre} en la venta {venta.codigo}"
            )
        if cantidad > disponible:
            raise ValueError(
                f"Solo se pueden devolver {disponible} unidades de "
                f"{producto.nombre} (vendidas: {vendida}, ya devueltas: {vendida - disponible})"
            )
        
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        codigo_dev = f"DEV-{self.dao.contador_devolucion():03d}"
        devolucion = Devolucion(venta, producto, cantidad, fecha, motivo, estado_producto, codigo_dev)
        self.dao.registrar_devolucion(devolucion)

        if estado_producto == "Bueno":
            producto.stock += cantidad

        self.devoluciones.insert(0, devolucion)
        return devolucion

    # --- Ventas e inventario ---
    def total_ventas(self):
        """Total vendida (a precio de producto) menos lo devuelto."""
        vendido = sum(venta.total for venta in self.ventas)
        devuelto = sum(d.producto.precio * d.cantidad for d in self.devoluciones)
        return round(vendido - devuelto, 2) + 0.00

    def unidades_por_producto(self):
        """Unidadesvendidas de cada producto, descontando devoluciones."""
        unidades = {}
        for venta in self.ventas:
            for d in venta.detalles:
                nombre = d.producto.nombre
                unidades[nombre] = unidades.get(nombre, 0) + d.cantidad
        for dev in self.devoluciones:
            unidades[dev.producto.nombre] -= dev.cantidad
        return unidades

    def unidades_vendidas(self):
        return sum (self.unidades_por_producto().values())

    def mas_vendidos(self,limite=4):
        ranking = [(n, c) for n, c in self.unidades_por_producto().items() if c > 0]
        ranking.sort(key=lambda item: item[1], reverse=True)
        return ranking[:limite]

    def filas_ventas(self):
        """"Una fila por producto vendido, la venta mas reciente primero."""
        return [
            (v.codigo, v.fecha, d.producto.nombre, d.cantidad, d.subtotal)
            for v in reversed(self.ventas)
            for d in v.detalles
        ]

    def stock_bajo(self, limite=5):
        bajos = [p for p in self.productos.values() if p.stock <= limite]
        return sorted(bajos, key=lambda p: p.stock)
