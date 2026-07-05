class Restaurante:
    def __init__(self):
        # Lista vacía para almacenar los objetos (Platillos y Bebidas)
        self.inventario_productos = []

    def agregar_producto(self, producto):
        self.inventario_productos.append(producto)
        print(f"'{producto.nombre}' ha sido registrado en el menú.")

    def mostrar_menu(self):
        print("\n" + "="*20 + " MENÚ DEL RESTAURANTE " + "="*20)
        if not self.inventario_productos:
            print("El menú está vacío por el momento.")
            return
            
        # Aquí se evidencia el polimorfismo al recorrer la lista dinámica
        for prod in self.inventario_productos:
            print(prod.mostrar_informacion())
        print("="*62)