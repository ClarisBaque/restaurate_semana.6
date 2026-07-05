from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main():
    # Inicializamos el servicio del restaurante
    mi_restaurante = Restaurante()

    print("--- Registrando productos ---")
    # Creamos al menos dos objetos de tipo Platillo
    plato1 = Platillo("Hamburguesa Artesanal", 9.50, 650)
    plato2 = Platillo("Ensalada César", 6.00, 320)

    # Creamos al menos dos objetos de tipo Bebida
    bebida1 = Bebida("Jugo Natural de Naranja", 2.50, 400)
    bebida2 = Bebida("Refresco de Cola", 1.80, 500)

    # Agregamos los objetos a la lista del restaurante
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    # Demostración del funcionamiento de la encapsulación y sus validaciones
    print("\n--- Probando validación de encapsulación ---")
    print(f"Precio actual de la hamburguesa: ${plato1.obtener_precio()}")
    
    # Intentamos poner un precio inválido (negativo)
    plato1.cambiar_precio(-2.00) 
    
    # Intentamos cambiar a un precio correcto
    plato1.cambiar_precio(10.00)
    print(f"Nuevo precio modificado de la hamburguesa: ${plato1.obtener_precio()}")

    # Mostramos el menú completo para evidenciar el polimorfismo en consola
    mi_restaurante.mostrar_menu()

if __name__ == "__main__":
    main()