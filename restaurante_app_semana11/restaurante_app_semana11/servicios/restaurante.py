from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta
from servicios.archivo_servicio import ArchivoServicio

class RestauranteServicio:
    def __init__(self):
        self.archivo_productos = "datos/productos.json"
        self.archivo_usuarios = "datos/usuarios.json"
        self.archivo_ventas = "datos/ventas.json"
        
        self.productos = []
        self.usuarios = []
        self.ventas = []
        
        self.cargar_datos()

    def cargar_datos(self):
        data_p = ArchivoServicio.cargar_json(self.archivo_productos)
        self.productos = [Producto.from_dict(p) for p in data_p]

        data_u = ArchivoServicio.cargar_json(self.archivo_usuarios)
        self.usuarios = [Usuario.from_dict(u) for u in data_u]

        data_v = ArchivoServicio.cargar_json(self.archivo_ventas)
        self.ventas = [Venta.from_dict(v) for v in data_v]

    def guardar_datos(self):
        ArchivoServicio.guardar_json(self.archivo_productos, [p.to_dict() for p in self.productos])
        ArchivoServicio.guardar_json(self.archivo_usuarios, [u.to_dict() for u in self.usuarios])
        ArchivoServicio.guardar_json(self.archivo_ventas, [v.to_dict() for v in self.ventas])

    def agregar_producto(self, producto):
        self.productos.append(producto)
        self.guardar_datos()

    def agregar_usuario(self, usuario):
        self.usuarios.append(usuario)
        self.guardar_datos()

    def agregar_venta(self, venta):
        self.ventas.append(venta)
        self.guardar_datos()