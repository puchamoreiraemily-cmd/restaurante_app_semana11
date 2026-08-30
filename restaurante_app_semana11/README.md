
# Restaurante App — Semana 11

**Estudiante:** Emily Silvana Pucha Moreira  
**Materia:** Programación Orientada a Objetos / Estructuras de Datos  
**Semana:** 11 — Persistencia de Datos Avanzada, Gestión de Ventas y Relaciones en JSON  

---

## ¿De qué trata el proyecto?

**Restaurante App** es una aplicación interactiva por consola desarrollada en Python para la gestión integral de productos, usuarios y ventas de un restaurante.

El objetivo principal de esta Semana 11 es consolidar la persistencia de datos mediante archivos JSON (`productos.json`, `usuarios.json`, `ventas.json`) usando el módulo nativo `json` de Python y *context managers* (`with open()`). Esto permite registrar transacciones complejas, controlar el stock disponible de los productos, relacionar clientes con productos mediante ventas y asegurar que los datos no se pierdan al cerrar el programa.

Los objetos de la aplicación se transforman a diccionarios para su guardado y se reconstruyen al iniciar el sistema. Además, se aplicaron principios avanzados de Programación Orientada a Objetos (POO), arquitectura en capas, control estricto de excepciones y el uso de estructuras de datos nativas de Python (`list`, `tuple`, `dict`, `set`).

---

## Estructura del proyecto

```text
restaurante_app_semana11/
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── .gitignore
├── main.py
└── README.md

```

*Nota: La carpeta `datos/` almacena los archivos JSON únicamente como ubicación física de almacenamiento en disco, respetando la separación lógica de la arquitectura.*

---

## Explicación Detallada de Módulos, Clases y Métodos

### 1. Capa de Modelos (`modelos/`)

Representa las entidades del dominio de la aplicación con sus atributos, propiedades y lógica de conversión.

* **`modelos/producto.py` (Clase `Producto`):**
* **Atributos:** `codigo` (str), `nombre` (str), `precio` (float), `stock` (int).
* **`__init__(...)`:** Constructor de la clase que inicializa y valida las propiedades del producto, incluyendo el control de inventario/stock.
* **`to_dict()`:** Convierte los atributos del objeto `Producto` en un diccionario nativo (`dict`) para su serialización a JSON.
* **`from_dict(data: dict)`:** Método estático que recibe un diccionario leído desde el JSON y retorna una nueva instancia de `Producto`.


* **`modelos/usuario.py` (Clase `Usuario`):**
* **Atributos:** `id_usuario` (str), `nombre` (str), `correo` (str).
* **`__init__(...)`:** Constructor que inicializa las propiedades de los clientes.
* **`to_dict()` / `from_dict()`:** Métodos encargados de la conversión bidireccional entre instancias de `Usuario` y diccionarios Python.


* **`modelos/venta.py` (Clase `Venta`):**
* **Atributos:** `id_venta` (str), `id_usuario` (str), `codigo_producto` (str), `cantidad` (int), `total` (float).
* **`__init__(...)`:** Constructor que almacena la relación entre la venta, el cliente y el producto adquirido.
* **`to_dict()` / `from_dict()`:** Métodos encargados de la conversión bidireccional entre instancias de `Venta` y diccionarios Python.



---

### 2. Capa de Servicios (`servicios/`)

Contiene la lógica de negocio, las validaciones y las operaciones de lectura/escritura en almacenamiento persistente.

* **`servicios/archivo_servicio.py` (Clase `ArchivoServicio`):**
* **`cargar_json(ruta)`:** Lee el archivo JSON en disco usando `with open(..., 'r')` y `json.load()`. Retorna la lista de diccionarios recuperada. Maneja excepciones como `FileNotFoundError`, `json.JSONDecodeError` y `PermissionError`.
* **`guardar_json(ruta, datos)`:** Escribe la lista de diccionarios en disco mediante `with open(..., 'w')` y `json.dump(..., indent=4)`.


* **`servicios/restaurante.py` (Clase `RestauranteServicio`):**
* **`__init__()`:** Inicializa las rutas a los archivos JSON (`productos.json`, `usuarios.json`, `ventas.json`), las colecciones en memoria y ejecuta la carga inicial de datos.
* **`cargar_datos()` / `guardar_datos()`:** Invoca la lectura/escritura de los archivos JSON y transforma diccionarios en objetos `Producto`, `Usuario` y `Venta`.
* **`realizar_venta(id_venta, id_usuario, codigo_producto, cantidad)`:** Valida que existan el usuario y el producto, comprueba que la cantidad sea positiva y que exista stock suficiente (`stock >= cantidad`). Disminuye el stock únicamente si la venta es válida y guarda los cambios en JSON.
* **`obtener_ventas_por_usuario(id_usuario)`:** Recorre la colección de ventas y filtra las transacciones asociadas a un cliente específico.



---

### 3. Capa de Interfaz y Control (`main.py`)

Gobernada por el flujo principal que interactúa con el usuario desde la terminal.

* **`menu_principal()`:** Despliega el panel interactivo, ejecuta un ciclo continuo `while True`, solicita la entrada de datos mediante `input()` y captura errores de usuario con bloques `try-except`.

---

## Módulos y Librerías Utilizadas

* **`json` (Librería nativa de Python):**
* **`json.load(file)`:** Deserializa una estructura JSON a objetos nativos de Python (`list` / `dict`).
* **`json.dump(obj, file, indent=4)`:** Serializa objetos Python a formato JSON en un archivo con sangría legible.


* **`os` (Librería nativa):** Utilizada para la verificación de rutas de archivos, existencia de carpetas y gestión del entorno de ejecución.

---

## Persistencia con JSON y Flujo de Datos

### Flujo de lectura al iniciar:

```text
Inicio de la aplicación (main.py)
        │
RestauranteServicio llama a ArchivoServicio.cargar_json()
        │
Leer datos/*.json mediante with open() y json.load()
        │
Convertir diccionarios a objetos mediante from_dict()
        │
Cargar objetos en las listas del servicio
        │
Desplegar menú interactivo en la terminal

```

### Flujo de guardado tras una venta:

```text
Usuario solicita realizar una venta
        │
Validar existencia de usuario, producto y verificar stock suficiente
        │
Disminuir stock del producto y registrar objeto Venta en memoria
        │
Convertir listas de objetos a diccionarios
        │
ArchivoServicio.guardar_json() actualiza productos.json y ventas.json

```

---

## Manejo de Excepciones

* **`ValueError`:** Capturado en `main.py` y lanzado en `restaurante.py` para evitar ingresos de datos no numéricos, IDs duplicados o intentos de venta con stock insuficiente.
* **`FileNotFoundError`:** Capturado en `archivo_servicio.py` cuando un archivo JSON no existe en la primera ejecución, permitiendo inicializar el sistema con listas vacías.
* **`json.JSONDecodeError`:** Capturado al leer los archivos JSON si el contenido está corrupto o mal formado, evitando que la aplicación colapse.
* **`PermissionError`:** Previene errores cuando el sistema operativo deniega los permisos de lectura o escritura sobre la carpeta `datos/`.

---

## ¿Dónde y por qué se usó cada estructura de datos?

* **Listas (`list`):** Se utilizan en `RestauranteServicio` (`self.productos`, `self.usuarios`, `self.ventas`) para almacenar colecciones dinámicas de objetos que requieren orden y operaciones frecuentes de iteración, búsqueda, filtrado y adición (`append`).
* **Tuplas (`tuple`):** Se utilizan en el menú principal para definir conjuntos inmutables de opciones que no cambian durante la ejecución.
* **Diccionarios (`dict`):** Se emplean para la conversión bidireccional entre los objetos de la aplicación e instancias JSON (`to_dict` y `from_dict`).
* **Conjuntos (`set`):** Utilizados para realizar filtrados únicos de elementos o categorías sin repeticiones de forma eficiente.

---

## 🧪 Pruebas Realizadas

1. **Prueba de Venta Exitosa (Stock suficiente):**
* Se registró una venta con stock suficiente. El sistema descontó las unidades vendidas, registró la transacción en `ventas.json` y actualizó el nuevo stock en `productos.json`.


2. **Prueba de Venta Fallida (Stock insuficiente):**
* Se intentó vender una cantidad superior al stock disponible. El sistema capturó la excepción `ValueError`, desplegó un mensaje de advertencia y no modificó los datos de inventario.


3. **Prueba de Persistencia tras Reinicio:**
* Se cerró completamente la aplicación y se volvió a ejecutar `python main.py`. Todos los usuarios, productos (con stock actualizado) y ventas previas se cargaron correctamente desde los archivos JSON.



---

## ¿Cómo ejecutar el programa?

1. Abre la terminal en la carpeta raíz del proyecto (`restaurante_app_semana11`).
2. Ejecuta el comando:
```bash
python main.py

```



---

## Reflexión personal

Integrar la gestión de ventas, el control de stock y la persistencia relacional en archivos JSON dentro de una arquitectura en capas nos permite consolidar el desarrollo de software estructurado y profesional. Desacoplar el almacenamiento de datos (`archivo_servicio.py`), la lógica de negocio (`restaurante.py`), el dominio (`modelos/`) y la interfaz (`main.py`) asegura que el código sea mantenible, escalable y modular. Además, el control estricto de excepciones garantiza que el programa responda de manera segura ante cualquier fallo del sistema o entrada errónea del usuario.

```

