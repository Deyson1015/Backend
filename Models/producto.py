from Backend.Database.conexion import mysql

class Producto:
    def __init__(self, id=None, nombre=None, precio=None, cantidad=None):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    @staticmethod
    def obtener_todos():
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()
        cursor.close()
        return productos

    @staticmethod
    def obtener_por_id(id):
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM productos WHERE id = %s", (id,))
        producto = cursor.fetchone()
        cursor.close()
        return producto

    def guardar(self):
        cursor = mysql.connection.cursor()
        cursor.execute(
            "INSERT INTO productos (nombre, precio, cantidad) VALUES (%s, %s, %s)",
            (self.nombre, self.precio, self.cantidad)
        )
        mysql.connection.commit()
        cursor.close()

    def actualizar(self):
        cursor = mysql.connection.cursor()
        cursor.execute(
            "UPDATE productos SET nombre=%s, precio=%s, cantidad=%s WHERE id=%s",
            (self.nombre, self.precio, self.cantidad, self.id)
        )
        mysql.connection.commit()
        cursor.close()

    @staticmethod
    def eliminar(id):
        cursor = mysql.connection.cursor()
        cursor.execute("DELETE FROM productos WHERE id = %s", (id,))
        mysql.connection.commit()
        cursor.close()
