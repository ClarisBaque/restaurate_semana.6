from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, nombre, precio, mililitros, disponible=True):
        # Inicializamos los atributos de la clase padre
        super().__init__(nombre, precio, disponible)
        # Atributo específico de Bebida
        self.mililitros = mililitros

    # Sobrescribimos el método para demostrar polimorfismo
    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()
        return f"{info_base} | Tamaño: {self.mililitros}ml"