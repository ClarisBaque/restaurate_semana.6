from modelos.producto import Producto

class Platillo(Producto):
    def __init__(self, nombre, precio, calorias, disponible=True):
        # Inicializamos los atributos de la clase padre
        super().__init__(nombre, precio, disponible)
        # Atributo específico de Platillo
        self.calorias = calorias

    # Sobrescribimos el método para demostrar polimorfismo
    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()
        return f"{info_base} | Calorías: {self.calorias} kcal"