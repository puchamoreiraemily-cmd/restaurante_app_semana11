# Informe Técnico: Aplicación de Principios SOLID en Proyecto Modular (restaurante_app)

**Estudiante:** Emily Pucha 
**Asignatura:** Programación Orientada a Objetos  
**Semana:** 8  


## 1. Descripción General del Sistema
Este proyecto consiste en un sistema de gestión modular para un restaurante desarrollado en Python. La aplicación permite administrar de forma interactiva tres entidades clave: **Productos generales**, **Bebidas** y **Clientes**, utilizando una interfaz de línea de comandos (consola) en tiempo de ejecución. 

El objetivo principal de la actividad no es solo resolver el problema de almacenamiento en memoria, sino estructurar el software bajo un diseño arquitectónico limpio, aplicando los principios fundamentales del desarrollo orientado a objetos: **S** (Responsabilidad Única), **O** (Abierto/Cerrado) y **L** (Sustitución de Liskov).


## 2. Estructura Completa del Repositorio
El código está estrictamente paquetizado y distribuido de forma modular en capas (Modelos, Servicios y Controlador de Interfaz) para evitar el acoplamiento y asegurar que cada componente sea testeable e independiente.

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py          # Inicializador que define la carpeta como paquete de Python
│   ├── producto.py          # Clase base para todos los artículos del restaurante
│   ├── bebida.py            # Clase especializada que extiende a Producto
│   └── cliente.py           # Clase independiente para la gestión de comensales
│
├── servicios/
│   ├── __init__.py          # Inicializador del paquete de servicios
│   └── restaurante.py       # Lógica de negocio, colecciones unificadas y validaciones
│
└── main.py                  # Punto de entrada, menú interactivo y captura de inputs