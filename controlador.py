from multiprocessing import Value
from re import S
from tkinter import messagebox
from modelo import VentasModelo
from vista import VistaVentas

class Controlador_Ventas:
    def __init__(self, ventana):
        self.modelo = VentasModelo()
        self.vista = VistaVentas(ventana, self)

        self.actualizar_precios() # Con esto cargamos los precios al iniciar
        self.actualizar_historial()
        self.actualizar_devoluciones()
  

    def nombre_productos(self):
        return [
            producto.nombre
            for producto in self.modelo.productos.values()
        ]

    def agregar_carrito(self):
        nombre_prod = self.vista.producto_seleccionado()

        if not nombre_prod:
            messagebox.showwarning("Atención", "Seleccione un Producto")
            return

        try:
            cant = int(self.vista.obtener_cantidad())
            if cant <= 0:
                messagebox.showwarning("Atención", "La cantidad debe ser mayor a 0")
                return
            
        except ValueError:
            messagebox.showerror("Error", "Ingresar cantidad válida")
            return


        #Obtener el producto seleccionado
        producto = self.modelo.buscar_producto(
            nombre_prod
        )
        
        try:
            self.modelo.agregar_carrito(producto, cant)
        except ValueError as error:
            messagebox.showwarning("Atencion", str(error))
            return

        self.actualizar_carrito()

    def actualizar_carrito(self):
        self.vista.actualizar_carrito(
            self.modelo.carrito,
            self.modelo.total_carrito()
        )

    def finalizar_pago(self):
        try:
            nombre_cliente = self.vista.obtener_nombre_cliente()
            opcion_pago = self.vista.obtener_metodo_pago()

            nueva_venta, comprobante, resultado_pago = (
                self.modelo.finalizar_venta(
                    nombre_cliente, opcion_pago
                )
            )
        except ValueError:
            messagebox.showwarning("Atencion","Solo se ptermire ingresar numeros")
            return

        self.vista.mostrar_comprobante(
            comprobante, resultado_pago
        )
        self.vista.mostrar_vista_comprobante()

        messagebox.showinfo(
            "Venta Exitosa", 
            f"Venta {nueva_venta.codigo} procesada con éxito.\n"
            f"Comprobante {comprobante.numero} generado."
        )
        
        self.actualizar_carrito()
        self.actualizar_precios()
        self.actualizar_historial()
        self.vista.limpiar_cliente()
       
    def filtrar_precios(self, event=None):
        filtro = self.vista.obtener_precios()
        productos = self.modelo.obtener_productos(filtro)
        self.vista.cargar_precios(productos)

    def actualizar_precios(self):
        productos = self.modelo.obtener_productos()
        self.vista.cargar_precios(productos)

    # ================
    # Devoluciones
    # ================
    def buscar_venta_devolucion(self, silencioso=False):
        """Busca la venta escrita y llena la lista de productos que se pueden devolver."""
        cod_venta = self.vista.obtener_codigo_venta().strip()

        if not cod_venta:
            messagebox.showwarning("Atención", "Ingrese el codigo de venta (ejem. V-001)")
            return None 

        venta = self.modelo.buscar_venta(cod_venta)
        if venta is None:
            self.vista.cargar_productos_devolucion([])
            self.vista.mostrar_mensaje_venta("Venta no encontrada")
            messagebox.showwarning(
                "Venta no encontrada",
                f"No se encontró la venta con código {cod_venta.upper()}).\n"
                "Verifique el codigo en la pestaña de 'Historial de Ventas'."
            )
            return None

        self.vista.mostrar_info_venta(venta)
        productos = self.modelo.productos_devolubles(venta)
        self.vista.cargar_productos_devolucion([p.nombre for p in productos])

        if not productos and not silencioso:
            messagebox.showinfo(
                "Sin productos por devolver",
                f"Todos los productos de la venta {venta.codigo} ya han sido devueltos."
            )
        return venta

    def mostrar_disponible_devolucion(self, event=None):
        """Al elegir un producto, muestra cuantas unidades se pueden devolver."""
        venta = self.modelo.buscar_venta(self.vista.obtener_codigo_venta())
        producto = self.modelo.buscar_producto(self.vista.producto_devolucion_seleccionado())
        if venta is None or producto is None:
            return
        disponible = self.modelo.cantidad_disponible_devolucion(venta, producto.codigo)
        self.vista.mostrar_disponible(disponible)

    def registrar_devolucion(self):
        cod_venta = self.vista.obtener_codigo_venta().strip()
        nombre_prod = self.vista.producto_devolucion_seleccionado()
        motivo = self.vista.obtener_motivo_devolucion().strip()
        estado = self.vista.obtener_estado_producto() or "Bueno"

        if not cod_venta:
            messagebox.showwarning("Atención", "Ingrese el codigo de venta")
            return
        if not nombre_prod:
            messagebox.showwarning("Atención", "Seleccione el producto a devolver")
            return
        if not motivo:
            messagebox.showwarning("Atención", "Seleccione el motivo de la devolución")
            return

        try:
            cant = int(self.vista.obtener_cantidad_devolucion())
        except ValueError:
            messagebox.showerror("Error", "Ingrese una cantidad válida (numero entero)")
            return
        if cant <= 0:
            messagebox.showwarning("Atención", "La cantidad debe ser mayor a 0")
            return

        producto = self.modelo.buscar_producto(nombre_prod)
        if producto is None:
            messagebox.showwarning("Atención", "Producto no encontrado")
            return

        try:
            devolucion = self.modelo.registrar_devolucion(
                cod_venta, producto.codigo, cant, motivo, estado
            )
        except ValueError as error:
            messagebox.showwarning("Atención", str(error))
            return

        if estado == "Bueno":
            nota = "El producto fue devuelto al stock."
        else:
            nota = "El producto esta dañado y no se devuelve al stock."

        messagebox.showinfo(
            "Devolucion registrada",
            f"Venta {devolucion.venta.codigo}: {devolucion.cantidad} unidades de {producto.nombre} devueltas.\n{nota}"
        )

        self.actualizar_precios()
        self.actualizar_devoluciones()
        self.vista.limpiar_campos_devolucion()
        self.buscar_venta_devolucion(silencioso=True) # Actualiza la lista de productos que se pueden devolver

    def actualizar_devoluciones(self):
        self.vista.cargar_devoluciones(self.modelo.devoluciones)

    def limpiar_devolucion(self):
        self.vista.limpiar_formulario_devolucion()

    # =====================
    # Historial de ventas
    # =====================
    def modelo_filas_historial(self, nombre=""):
        nombre = nombre.strip().casefold()
        return [
            (v.codigo, v.fecha, "Boleta de Venta", v.cliente.nombre)
            for v in self.modelo.ventas
            if nombre in v.cliente.nombre.casefold()
        ]

    def actualizar_historial(self):
        """Recarga la tabla con las ventas (aplicando el filtro del buscador)."""
        filas = self.modelo_filas_historial(self.vista.obtener_busqueda_historial())
        self.vista.cargar_historial(filas)
        self.vista.limpiar_detalle_historial()

    def buscar_historial(self):
        nombre = self.vista.obtener_busqueda_historial()
        filas = self.modelo_filas_historial(nombre)
        self.vista.cargar_historial(filas)
        self.vista.limpiar_detalle_historial()
        if not filas and nombre.strip():
            messagebox.showinfo(
                "Sin resultados",
                f"No se encontraron ventas para el cliente '{nombre.strip()}'."
            )

    def mostrar_detalle_historial(self, event=None):
        codigo = self.vista.codigo_historial_seleccionado()
        if not codigo:
            return
        venta = self.modelo.buscar_venta(codigo)
        if venta is None:
            return
        datos_venta = (
            venta.codigo, venta.fecha, "Boleta de Venta", "",
            venta.cliente.nombre, "", venta.total
        )
        detalles = [
            (venta.codigo, d.producto.nombre, d.cantidad,
             d.producto.obtener_precio(), d.subtotal)
            for d in venta.detalles
        ]
        self.vista.mostrar_detalle_historial(datos_venta, detalles)

    def usar_en_devolucion(self, event=None):
        """Doble clic en una venta: pasa su codigo a la pestaña de devoluciones."""
        codigo = self.vista.codigo_historial_seleccionado()
        if not codigo:
            return
        self.vista.poner_codigo_devolucion(codigo)
        self.vista_venta_devolucion()
    