import sqlite3

class InventarioModel:
    def __init__(self, db_path="inventario.db"):
        self.conn = sqlite3.connect(db_path)
        self.create_table()

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL
            )
        ''')
        self.conn.commit()

    def agregar_producto(self, nombre, cantidad, precio):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)", (nombre, cantidad, precio))
        self.conn.commit()

    def obtener_productos(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM productos")
        return cursor.fetchall()

    def eliminar_producto(self, producto_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM productos WHERE id = ?", (producto_id,))
        self.conn.commit()
