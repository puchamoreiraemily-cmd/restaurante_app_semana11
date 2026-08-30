import os
from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta
from servicios.archivo_servicio import ArchivoServicio

class RestauranteServicio:
    def __init__(self):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.ruta_productos = os.path.join(base_dir, "datos", "productos.json")
        self.ruta_usuarios = os.path.join(base_dir, "datos", "usuarios.json")
        self.ruta_ventas = os.path.join(base_dir, "datos", "ventas.json")

        self.productos = []
        self.usuarios = []
        self.ventas = []
        self.cargar_datos()

    def cargar_datos(self):
        datos_p = ArchivoServicio.cargar_json(self.ruta_productos)
        self.productos = [Producto.from_dict(d) for d in datos_p]

        datos_u = ArchivoServicio.cargar_json(self.ruta_usuarios)
        self.usuarios = [Usuario.from_dict(d) for d in datos_u]

        datos_v = ArchivoServicio.cargar_json(self.ruta_ventas)
        self.ventas = [Venta.from_dict(d) for d in datos_v]

    def guardar_datos(self):
        ArchivoServicio.guardar_json(self.ruta_productos, [p.to_dict() for p in self.productos])
        ArchivoServicio.guardar_json(self.ruta_usuarios, [u.to_dict() for u in self.usuarios])
        ArchivoServicio.guardar_json(self.ruta_ventas, [v.to_dict() for v in self.ventas])

    def agregar_producto(self, codigo: str, nombre: str, precio: float, stock: int):
        if any(p.codigo == codigo for p in self.productos):
            raise ValueError("El código del producto ya existe.")
        nuevo = Producto(codigo, nombre, precio, stock)
        self.productos.append(nuevo)
        self.guardar_datos()

    def agregar_usuario(self, id_usuario: str, nombre: str, correo: str):
        if any(u.id_usuario == id_usuario for u in self.usuarios):
            raise ValueError("El ID del usuario ya existe.")
        nuevo = Usuario(id_usuario, nombre, correo)
        self.usuarios.append(nuevo)
        self.guardar_datos()

    def realizar_venta(self, id_venta: str, id_usuario: str, codigo_producto: str, cantidad: int) -> Venta:
        usuario = next((u for u in self.usuarios if u.id_usuario == id_usuario), None)
        if not usuario:
            raise ValueError("El usuario especificado no existe.")

        producto = next((p for p in self.productos if p.codigo == codigo_producto), None)
        if not producto:
            raise ValueError("El producto especificado no existe.")

        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0.")

        if producto.stock < cantidad:
            raise ValueError(f"Stock insuficiente. Stock disponible: {producto.stock}")

        if any(v.id_venta == id_venta for v in self.ventas):
            raise ValueError("El ID de venta ya existe.")

        # Descuento de stock y cálculo de total
        producto.stock -= cantidad
        total = producto.precio * cantidad
        nueva_venta = Venta(id_venta, id_usuario, codigo_producto, cantidad, total)
        self.ventas.append(nueva_venta)

        # Persistencia en archivos JSON
        self.guardar_datos()

        # Retorna la instancia creada para evitar el resultado None
        return nueva_venta

    def obtener_ventas_por_usuario(self, id_usuario: str) -> list:
        return [v for v in self.ventas if v.id_usuario == id_usuario]