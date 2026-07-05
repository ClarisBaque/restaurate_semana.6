class Producto:
    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        # Usamos doble guion bajo para encapsular el atributo del precio
        self.__precio = 0.0
        self.disponible = disponible
        
        # Asignamos el precio usando el método de validación
        self.cambiar_precio(precio)

    # Getter para obtener el precio protegido
    def obtener_precio(self):
        return self.__precio

    # Setter con las validaciones obligatorias de la tarea
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio <= 0:
            print(f"Error: El precio de '{self.nombre}' debe ser mayor a cero.")
        else:
            self.__precio = nuevo_precio

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Producto: {self.nombre} | Precio: ${self.__precio:.2f} | Estado: {estado}"