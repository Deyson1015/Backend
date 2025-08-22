from models.inventario_model import InventarioModel

class InventarioController:
    def __init__(self):
        self.model = InventarioModel()

    def run(self):
        while True:
            print("\n--- Inventario ---")
            print("1. Agregar producto")
            print("2. Ver productos")
            print("3. Eliminar producto")
            print("4. Salir")
            opcion = input("Seleccione una opción: ")
            if opcion == "1":
                nombre = input("Nombre: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                self.model.agregar_producto(nombre, cantidad, precio)
                print("Producto agregado.")
            elif opcion == "2":
                productos = self.model.obtener_productos()
                for p in productos:
                    print(f"ID: {p[0]}, Nombre: {p[1]}, Cantidad: {p[2]}, Precio: {p[3]}")
            elif opcion == "3":
                producto_id = int(input("ID del producto a eliminar: "))
                self.model.eliminar_producto(producto_id)
                print("Producto eliminado.")
            elif opcion == "4":
                print("Saliendo...")
                break
            else:
                print("Opción inválida.")
