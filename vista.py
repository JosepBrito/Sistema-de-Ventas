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


        #Agregar y ponerles nombre a las pestañas
        self.notebook.add(self.registro, text=" -Resgistro de Ventas- ")
        self.notebook.add(self.precios, text=" -Consultar Precios- ")
        self.notebook.add(self.comprobante, text=" -Comprobante de Venta- ")

        self.modulo_registro()
        self.modulo_precio()
        self.modulo_comprobante()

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
#{}[]