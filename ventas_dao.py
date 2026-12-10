from database import conectar

class VentasDAO:
    def registrar():
        conexion = conectar()
        cursor = conexion.cursor()
        conexion.commit()
        conexion.close()

    def listar():
        conexion = conectar()
        cursor = conexion.cursor()
        conexion.commit()
        conexion.close()
    
    def eliminar():
        conexion = conectar()
        cursor = conexion.cursor()
        conexion.commit()
        conexion.close()

    def actualizar():
        conexion = conectar()
        cursor = conexion.cursor()
        conexion.commit()
        conexion.close()