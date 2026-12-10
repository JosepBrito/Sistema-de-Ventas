import tkinter as tk
from controlador import Controlador_Ventas



if __name__ == "__main__":
    ventana=tk.Tk()
    sistema = Controlador_Ventas(ventana)
    ventana.mainloop()