import tkinter as tk
from tkinter import ttk

class VistaVentas:
    def __init__(self, ventana, controlador):
        #Crear la ventana principal
        self.ventana = ventana
        self.controlador = controlador
        self.ventana.title("Sistema de Ventas")
        self.ventana.geometry("900x600")

        #Para poder crear las pesatañas se usara "notebook"
        self.notebook = ttk.Notebook(self.ventana)
        self.notebook.pack(padx=5, pady=5,fill="both", expand=True)

        #Crear las pestañas que requerira el sistema
        self.registro = ttk.Frame(self.notebook)
        self.precios = ttk.Frame(self.notebook)
        self.comprobante = ttk.Frame(self.notebook)
        self.historial = ttk.Frame(self.notebook)
        self.devoluciones = ttk.Frame(self.notebook)


        #Agregar y ponerles nombre a las pestañas
        self.notebook.add(self.registro, text=" -Registro de Ventas- ")
        self.notebook.add(self.precios, text=" -Consultar Precios- ")
        self.notebook.add(self.comprobante, text=" -Comprobante de Venta- ")
        self.notebook.add(self.historial, text=" -Historial de Ventas- ")
        self.notebook.add(self.devoluciones, text=" -Devoluciones- ")

        self.modulo_registro()
        self.modulo_precio()
        self.modulo_comprobante()
        self.modulo_historial()
        self.modulo_devoluciones()

    #--- Pestaña 1 ---Crear el modulo donde estaran las funciones del registro de ventas
    def modulo_registro(self):
        #Titulo del modulo
        datos = ttk.LabelFrame(self.registro, text="Datos del Cliente y Producto")
        datos.pack(padx=10, pady=5, fill="x")

        #Seccion del Nombre del cliente
        ttk.Label(datos, text="Cliente: ").grid(row=0, padx=5, pady=5)
        self.texto_cliente = ttk.Entry(datos, width=22)
        self.texto_cliente.grid(row=0, column=1, padx=5, pady=5)

        #Seccion de los productos (productos agregados)
        ttk.Label(datos,text="Producto: ").grid(row=0, column=2, padx=5, pady=5)
        self.produc_combo = ttk.Combobox(datos, values=self.controlador.nombre_productos(), width=20)
        self.produc_combo.grid(row=0, column=3, padx=5, pady=5)

        #Cantidad de productos de comprar el cliente
        ttk.Label(datos,text="Cant: ").grid(row=0,column=4, padx=5, pady=5)
        self.cant = ttk.Spinbox(datos, from_=1, to=100, width=5)
        self.cant.set(1)
        self.cant.grid(row=0,column=5, padx=5, pady=5)

        #Boton para agregar registrar lo que comprara
        boton1 = ttk.Button(datos,text="Añadir al carrito", command=self.controlador.agregar_carrito)
        boton1.grid(row=0, column=6, padx=5, pady=5)

        #Informaciuon de la venta (Hecho en celdas con "TreeView")
        self.inf_venta=ttk.Treeview(self.registro,columns=("Producto","Precio","Cant.","SubTotal"),show="headings")
        for col in ("Producto","Precio","Cant.","SubTotal"): #Para las columnas con el nombre asignado se mostrara con ese mismo nombre
            self.inf_venta.heading(col, text=col)
        self.inf_venta.pack(fill="both",padx=10,pady=5,expand=True)

        #Metodo de Pago (StringVar para guardar info.) (con Radiobutton para crear botones)
        pago = ttk.LabelFrame(self.registro, text="Metodo de pago")
        pago.pack(fill="x",padx=10 ,pady=5)

        self.metodo_pago = tk.StringVar(value="Efectivo")
        self.radio_efectivo = ttk.Radiobutton(
            pago,
            text="Efectivo",
            variable=self.metodo_pago,
            value="Efectivo"
        )
        self.radio_tarjeta = ttk.Radiobutton(
            pago,
            text="Tarjeta de Credito",
            variable=self.metodo_pago,
            value="Tarjeta"
        )
        self.radio_transferencia = ttk.Radiobutton(
            pago,
            text="Yape / Plin",
            variable=self.metodo_pago,
            value="Transferencia"
        )
        self.radio_efectivo.grid(row=0,column=1,padx=12, pady=5)
        self.radio_tarjeta.grid(row=0,column=2,padx=12, pady=5)
        self.radio_transferencia.grid(row=0,column=3,padx=12, pady=5)

        self.total=ttk.Label(pago, text="Total es S/. 0.00", font=("Arial", 10, "bold"))
        self.total.grid(row=0, column=4, padx=20,)

        pagar = ttk.Button(pago, text="Finalizar Venta", command=self.controlador.finalizar_pago)
        pagar.grid(row=0,column=5,padx=10,pady=5)


    #--- Pestaña 2 ---> Consultar Precios
    def modulo_precio(self):
        busqueda = ttk.Frame(self.precios)
        busqueda.pack(fill="x",padx=10, pady=5)

        ttk.Label(busqueda,text="Buscar Producto:").pack(side="left", padx=5)
        self.buscar_precio = ttk.Entry(busqueda)
        self.buscar_precio.pack(side="left",padx=5, fill="x", expand=True)
        self.buscar_precio.bind("<KeyRelease>", self.controlador.filtrar_precios)

        #Mostrar la lista de los productos
        self.tabla_precios = ttk.Treeview(self.precios, columns=("Codigo", "Nombre", "Precio", "Stock"), show="headings")
        for c in ("Codigo", "Nombre", "Precio", "Stock"):
            self.tabla_precios.heading(c,text=c)
        self.tabla_precios.pack(fill="both", expand=True, padx=10, pady=5)


    #--- Pestaña 3 ---> Comprobante de Venta
    def modulo_comprobante(self):
        frame = ttk.LabelFrame(self.comprobante,text="Visor de Comprobante")
        frame.pack(padx=20, pady=20, fill="both", expand=True)

        self.txt_comprobante  = tk.Text(frame, font=("Courier New", 10), width= 65, height=22)
        self.txt_comprobante.pack(padx=10, pady=10, fill="both", expand=True)
        self.txt_comprobante.insert("1.0", "Aún no se ha emitido ningún comprobante. \nRealice una venta en la pestaña 'Registro de Ventas' para visulizarlo aquí.")
        self.txt_comprobante.config(state="disabled")

    def actualizar_carrito(self, detalles, total):
        for item in self.inf_venta.get_children():
            self.inf_venta.delete(item)

        for detalle in detalles:
            self.inf_venta.insert("","end",values=(
                detalle.producto.nombre,
                f"S/. {detalle.producto.obtener_precio():.2f}",
                detalle.cantidad,
                f"S/. {detalle.subtotal:.2f}"),
            )
        self.total.config(text=f"Total es S/. {total:.2f}")

    def cargar_precios(self, productos):
        for item in self.tabla_precios.get_children():
            self.tabla_precios.delete(item)

        for producto in productos:
            self.tabla_precios.insert("","end", values=(
                producto.codigo,
                producto.nombre,
                f"S/. {producto.obtener_precio():.2f}",
                producto.stock),
            )

    def mostrar_comprobante(self, comprobante, resultado_pago):
        texto = comprobante.generar_ticket(resultado_pago)
        self.txt_comprobante.config(state="normal")
        self.txt_comprobante.delete("1.0","end")
        self.txt_comprobante.insert("1.0",texto)
        self.txt_comprobante.config(state="disabled")

    def mostrar_vista_comprobante(self):
        self.notebook.select(self.comprobante)

    def limpiar_cliente(self):
        self.texto_cliente.delete(0, "end")

    def obtener_nombre_cliente(self):
        return self.texto_cliente.get()

    def producto_seleccionado(self):
        return self.produc_combo.get()

    def obtener_cantidad(self):
        return self.cant.get()

    def obtener_metodo_pago(self):
        return self.metodo_pago.get()

    def obtener_precios(self):
        return self.buscar_precio.get()

    #--- Pestaña 4 ---> Historial de Ventas
    def modulo_historial(self):
        seccion = ttk.LabelFrame(self.historial, text="1. Historial de Ventas")
        seccion.pack(fill="both",expand=True, padx=10, pady=5)

        busqueda = ttk.Frame(seccion)
        busqueda.pack(fill="x", padx=10, pady=5)
        ttk.Label(busqueda,text="Cliente:").pack(side="left", padx=5)
        self.entry_buscar_historial = ttk.Entry(busqueda)
        self.entry_buscar_historial.pack(side="left", padx=5, fill="x", expand=True)
        self.entry_buscar_historial.bind("<Return>", lambda e: self.controlador.buscar_historial())
        ttk.Button(busqueda, text="Buscar",
                   command=self.controlador.buscar_historial).pack(side="left",padx=5)
        ttk.Label(seccion, text="Sin nombre se muesta las ventas mas recientes"
                  ).pack(anchor="w",padx=10)

        marco_tabla = ttk.Frame(seccion)
        marco_tabla.pack(fill="both", expand=True, padx=5, pady=5)
        columnas = ("Codigo de Venta", "Fecha", "Tipo de Comprobante", "Cliente")
        self.tabla_historial = ttk.Treeview(marco_tabla,columns=columnas, show="headings",
                                            height=7, selectmode="browse")
        for col in columnas:
            self.tabla_historial.heading(col, text=col)
            self.tabla_historial.column(col, width=150, anchor="center")
        scroll = ttk.Scrollbar(marco_tabla, orient="vertical", command=self.tabla_historial.yview)
        self.tabla_historial.configure(yscrollcommand=scroll.set)
        self.tabla_historial.pack(side="left", fill="both",expand=True)
        scroll.pack(side="right", fill="y")
        self.tabla_historial.bind("<<TreeviewSelect>>", self.controlador.mostrar_detalle_historial)
        self.tabla_historial.bind("<Double-1>", self.controlador.usar_en_devolucion)

        # --- seccion 2 --- Detalle de venta ---
        detalle = ttk.LabelFrame(self.historial, text="2. Detalle de venta")
        detalle.pack(fill="both",expand=True,padx=10,pady=5)

        cabecera = ttk.Frame(detalle)
        cabecera.pack(fill="x", padx=5, pady=5)
        self.lbl_det_codigo = ttk.Label(cabecera, text="Codigo de venta: -")
        self.lbl_det_fecha = ttk.Label(cabecera, text="Fecha: -")
        self.lbl_det_cliente = ttk.Label(cabecera, text="Tipo de Cliente: -")
        self.lbl_det_tipo = ttk.Label(cabecera,text="Tipo de Comprobante: -")
        self.lbl_det_codigo.grid(row=0, column=0, sticky="w", padx=10, pady=2)
        self.lbl_det_fecha.grid(row=0, column=1, sticky="w", padx=10, pady=2)
        self.lbl_det_cliente.grid(row=1, column=0, sticky="w", padx=10, pady=2)
        self.lbl_det_tipo.grid(row=1, column=1, sticky="w", padx=10, pady=2)

        columnas_det = ("Producto", "Cantidad", "Precio Unitario", "Subtotal")
        self.tabla_detalle_historial = ttk.Treeview(detalle, columns=columnas_det,
                                                    show="headings", height=5)
        for col in columnas_det:
            self.tabla_detalle_historial.heading(col, text=col)
            self.tabla_detalle_historial.column(col, width=150, anchor="center")
        self.tabla_detalle_historial.pack(fill="both", expand=True, padx=5, pady=5)

        self.lbl_det_total = ttk.Label(detalle, text="Total: S/. 0.00")
        self.lbl_det_total.pack(anchor="e", padx=10 ,pady=5)

    # --- Metodos que usa el Historial
    def obtener_busqueda_historial(self):
        return self.entry_buscar_historial.get()

    def cargar_historial(self, filas):
        for item in self.tabla_historial.get_children():
            self.tabla_historial.delete(item)
        for fila in filas:
            self.tabla_historial.insert("", "end", values=fila)
    
    def codigo_historial_seleccionado(self):
        selccion = self.tabla_historial.selection()
        if not selccion:
            return None
        return self.tabla_historial.item(selccion[0], "values")[0]

    def  mostrar_detalle_historial(self, venta, detalles):
        codigo, fecha, tipo, _, cliente, _, total = venta
        self.lbl_det_codigo.config(text=f"Codigo de venta: {codigo}")
        self.lbl_det_fecha.config(text=f"Fecha: {fecha}")
        self.lbl_det_cliente.config(text=f"Cliente: {cliente}")
        self.lbl_det_tipo.config(text=f"Tipo de comprobante: {tipo}")
        for item in self.tabla_detalle_historial.get_children():
            self.tabla_detalle_historial.delete(item)
        for _, producto, cantidad, precio, subtotal in detalles:
            self.tabla_detalle_historial.insert("", "end", values=(
                producto, cantidad, f"S/. {precio:.2f}", f"S/. {subtotal:.2f}"))
        self.lbl_det_total.config(text=f"Total: S/. {total:.2f}")

    def limpiar_detalle_historial(self):
        self.lbl_det_codigo.config(text="Codigo de venta: -")
        self.lbl_det_fecha.config(text="Fecha: -")
        self.lbl_det_cliente.config(text="Cliente: -")
        self.lbl_det_tipo.config(text="Tipo de comprobante: -")
        for item in self.tabla_detalle_historial.get_children():
            self.tabla_detalle_historial.delete(item)
        self.lbl_det_total.config(text="Total: S/. 0.00")

    def poner_codigo_devolucion(self, codigo):
        self.entry_codigo_venta.delete(0, "end")
        self.entry_codigo_venta.insert(0, codigo)
        self.notebook.select(self.devoluciones)

    # --- Pestaña Devoluciones ---
    def modulo_devoluciones(self):
        # --- Registrar devolucion
        registro = ttk.LabelFrame(self.devoluciones,text="1. Registrar devolucion")
        registro.pack(fill="x", padx=10, pady=5)

        ttk.Label(registro, text="Codigo de venta:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.entry_codigo_venta = ttk.Entry(registro, width=16)
        self.entry_codigo_venta.grid(row=0, column=1, sticky="w", padx=5, pady=5)
        self.entry_codigo_venta.bind("<Return>", lambda e: self.controlador.buscar_venta_devolucion())
        ttk.Button(registro, text="Buscar venta",
                   command=self.controlador.buscar_venta_devolucion).grid(row=0, column=2, padx=5, pady=5)
        ttk.Label(registro, text="Ejemplo: V-001").grid(row=0, column=3,sticky="w", padx=5, pady=5)

        #Fila 1
        self.lbl_info_venta = ttk.Label(
            registro, text="Paso 1: Escribe el codigo de la venta y presione 'Buscar venta'.")
        self.lbl_info_venta.grid(row=1, column=0, columnspan=5, sticky="w", padx=5, pady=5)

        ttk.Label(registro, text="Producto:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.combo_producto_dev = ttk.Combobox(registro, state="readonly", width=28)
        self.combo_producto_dev.grid(row=2, column=1, columnspan=2, sticky="w", padx=5, pady=5)
        self.combo_producto_dev.bind("<<ComboboxSelected>>", self.controlador.mostrar_disponible_devolucion)

        ttk.Label(registro, text="Cantidad:").grid(row=2, column=3, sticky="e", padx=5, pady=5)
        self.spin_cantidad_dev = ttk.Spinbox(registro, from_=1, to=1, width=6)
        self.spin_cantidad_dev.set(1)
        self.spin_cantidad_dev.grid(row=2, column=4, sticky="w", padx=5, pady=5)

        self.lbl_disponible = ttk.Label(registro, text="Paso 2: Seleccione el producto a devolver.")
        self.lbl_disponible.grid(row=3, column=0, columnspan=5, sticky="w", padx=5, pady=2)

        #Fila 4: Motivo y estado
        ttk.Label(registro, text="Motivo").grid(row=4, column=0, sticky="e", padx=5, pady=2)
        self.combo_motivo_dev = ttk.Combobox(
            registro, state="readonly", width=28, 
            values=["Producto defectuoso", "Error en el pedido", "Cambio de opinion", "Otro"])
        self.combo_motivo_dev.grid(row=4, column=1, columnspan=2, sticky="w", padx=5, pady=5)

        ttk.Label(registro, text="Estado del producto").grid(row=4, column=3, sticky="e", padx=5, pady=5)
        self.estado_producto = tk.StringVar(value="Bueno")
        estado = ttk.Frame(registro)
        estado.grid(row=4,column=4,sticky="w", padx=5, pady=5)
        ttk.Radiobutton(estado, text="Bueno", variable=self.estado_producto, value="Bueno").pack(side="left", padx=3)
        ttk.Radiobutton(estado, text="Dañado", variable=self.estado_producto, value="Dañado").pack(side="left", padx=3)

        botones = ttk.Frame(registro)
        botones.grid(row=5, column=0, columnspan=5, pady=8)
        ttk.Button(botones, text="Registrar devolucion",
                   command=self.controlador.registrar_devolucion).pack(side="left", padx=5)
        ttk.Button(botones, text="Limpiar",
                   command=self.controlador.limpiar_devolucion).pack(side="left", padx=5)

        historial = ttk.LabelFrame(self.devoluciones, text="2. Devoluciones registradas")
        historial.pack(fill="both", expand=True, padx=10, pady=5)

        columnas = ("Codigo de venta", "Producto", "Cantidad", "Motivo", "Estado", "Fecha")
        self.tabla_devoluciones = ttk.Treeview(historial, columns=columnas, show="headings", height=8)
        anchos = (110, 170, 70, 160, 80, 130)
        for col, ancho in zip(columnas, anchos):
            self.tabla_devoluciones.heading(col, text=col)
            self.tabla_devoluciones.column(col, width=ancho, anchor="center")
        scroll = ttk.Scrollbar(historial, orient="vertical", command=self.tabla_devoluciones.yview)  
        self.tabla_devoluciones.configure(yscrollcommand=scroll.set) 
        self.tabla_devoluciones.pack(side="left", fill="both", expand=True, padx=(5, 0), pady=5) 
        scroll.pack(side="right", fill="y", pady=5, padx=(0,5))

    def obtener_codigo_venta(self):
        return self.entry_codigo_venta.get()

    def producto_devolucion_seleccionado(self):
        return self.combo_producto_dev.get()

    def obtener_cantidad_devolucion(self):
        return self.spin_cantidad_dev.get()

    def obtener_motivo_devolucion(self):
        return self.combo_motivo_dev.get()

    def obtener_estado_producto(self):
        return self.estado_producto.get()

    def mostrar_info_venta(self, venta):
        self.lbl_info_venta.config(
            text=(f"Cliente:  {venta.cliente.nombre} | Fecha: {venta.fecha} | "
                  f"Pago: {venta.metodo_pago} | Total: S/. {venta.total:.2f}")
        )

    def mostrar_mensaje_venta(self, texto):
        self.lbl_info_venta.config(text=texto)

    def cargar_productos_devolucion(self, nombres):
        self.combo_producto_dev.config(values=nombres)
        self.combo_producto_dev.set("")
        self.spin_cantidad_dev.config(to=1)
        self.spin_cantidad_dev.set(1)
        if nombres:
            self.lbl_disponible.config(text="Paso 2: seleccione el producto a devolver.")
        else:
            self.lbl_disponible.config(text="Esta venta no tiene productos disponibles para devolver.")

    def mostrar_disponible(self,disponible):
        self.lbl_disponible.config(text=f"Unidades que se pueden devolver de este producto: {disponible}")    
        self.spin_cantidad_dev.config(to=max(disponible, 1))
        self.spin_cantidad_dev.set(1)

    def cargar_devoluciones(self, devoluciones):
        for item in self.tabla_devoluciones.get_children():
            self.tabla_devoluciones.delete(item)
        for dev in devoluciones:
            self.tabla_devoluciones.insert("", "end", values=(
                dev.venta.codigo,
                dev.producto.nombre,
                dev.cantidad,
                dev.motivo,
                dev.estado_producto,
                dev.fecha),
            )
    
    def limpiar_campos_devolucion(self):
        """Limpia producto, cantidad, motivo y estado (conserva el codigo de venta). """
        self.combo_producto_dev.set("")
        self.spin_cantidad_dev.config(to=1)
        self.spin_cantidad_dev.set(1)
        self.combo_motivo_dev.set("")
        self.estado_producto.set("Bueno")

    def limpiar_formulario_devolucion(self):
        """Limpia todo el formulario, incluido el codigo de la venta."""
        self.entry_codigo_venta.delete(0, "end")
        self.combo_producto_dev.config(values=[])
        self.limpiar_campos_devolucion()
        self.lbl_info_venta.config(text="Paso 1: Escriba el códio de venta y presione 'Buscar venta'.")
        self.lbl_disponible.config(text="Paso 2: Seleccione el producto a devolver.")