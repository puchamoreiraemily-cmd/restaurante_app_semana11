Sistema de Gestión de Restaurante - Semana 11

Este proyecto es una aplicación modular desarrollada en **Python** para la gestión de un restaurante. Implementa los principios de la **Programación Orientada a Objetos (POO)** y utiliza archivos **JSON** para garantizar la persistencia de datos de productos, usuarios y ventas.

---

  Estructura del Proyecto

El repositorio está organizado en paquetes y módulos independientes para mantener una separación clara de responsabilidades:

```text
restaurante_app_semana11/
│
├── datos/                  # Persistencia de datos en formato JSON
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
│
├── modelos/                # Clases principales del dominio (POO)
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
│
├── servicios/              # Lógica de negocio y manejo de archivos
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
│
├── .gitignore              # Archivos ignorados por Git (__pycache__, etc.)
├── main.py                 # Punto de entrada y menú interactivo
└── README.md               # Documentación del proyecto