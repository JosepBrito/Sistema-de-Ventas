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
        self.vista.limpiar_cliente()
       
    def filtrar_precios(self, event=None):
        filtro = self.vista_obtener_precios()
        productos = self.modelo.obtener_productos(filtro)
        self.vista.cargar_precios(productos)

    def actualizar_precios(self):
        productos = self.modelo.obtener_productos()
        self.vista.cargar_precios(productos)

    def registrar_devolucion(self):
        cod_venta= self.vista.obtener_codigo_venta().strip()
        nombre_prod= self.vista.producto_devolucion_seleccionado()
        motivo= self.vista.obtener_motivo_devolucion().strip()
        estado= self.vista.obtener_estado_producto() or "Bueno"

        if not cod_venta or not nombre_prod:
            messagebox.showwarning("Atención", "Ingrese el código de venta y selecciona un producto")
            return
        try:
            cant= int(self.vista.obtener_cantidad_devolucion())
            if cant <=0:
                messagebox.showwarning("Atención", "La cantidad debe ser mayor a 0")
        except ValueError:
            messagebox.showwarning("Error", "ingresa una cantidad valida")
            return
        producto= self.modelo.buscar_producto(nombre_prod)
        if producto is None:
            messagebox.showwarning("Atención", "Producto no encontrado")
            return
        try:
            self.modelo.registrar_devolucion(
                cod_venta,producto.codigo, cant, motivo, estado
            )
        except ValueError as error:
            messagebox.showwarning("Atencioón", str(error))
            return
        messagebox.showinfo("Información", "Devolución registrada con éxito")
        self.actualizar_precios()
