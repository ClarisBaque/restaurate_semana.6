# Sistema de Gestión - Restaurante App

**Institución:** Universidad Estatal Amazónica  
**Estudiante:** Baque Alejandro Claris Lilibeth  
**Asignatura:** Programación Orientada a Objetos  
**Período:** Semana 6  

## Descripción General
Este proyecto consiste en el desarrollo de una versión mejorada y modular del sistema `restaurante_app` utilizando Python. El objetivo principal es estructurar una jerarquía de clases basada en los productos de un restaurante, aplicando de forma rigurosa los pilares fundamentales de la Programación Orientada a Objetos (POO): herencia, encapsulación y polimorfismo.

## Estructura del Proyecto
El código se organiza respetando fielmente la arquitectura modular y la distribución de paquetes solicitada en la guía práctica:

RESTAURANTE_SEMANA.6/
│
├── modelos/
│   ├── __init__.py
│   ├── bebida.py
│   ├── platillo.py
│   └── producto.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
└── README.md

## Justificación Técnica de los Principios POO

* **Herencia:** Se diseñó la clase padre `Producto` para centralizar los atributos comunes (`nombre`, `precio`, `disponible`). Las clases especializadas `Platillo` (que agrega `calorias`) y `Bebida` (que agrega `mililitros`) heredan directamente de la clase base utilizando el constructor `super()`.
* **Encapsulación:** El atributo del precio se configuró como privado (`__precio`) para proteger la integridad de los datos internos del objeto. Su acceso y modificación externa están restringidos a los métodos públicos `obtener_precio()` y `cambiar_precio()`, los cuales integran la lógica de validación para impedir valores negativos o iguales a cero.
* **Polimorfismo:** Se aplicó la sobrescritura del método `mostrar_informacion()` en las clases hijas. Al recorrer dinámicamente la lista de productos administrada por el servicio `Restaurante`, el programa identifica de forma automática el tipo de objeto en tiempo de ejecución, desplegando los detalles específicos de cada uno.