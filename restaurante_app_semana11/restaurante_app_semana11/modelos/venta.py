class Venta:
    def __init__(self, id_usuario, codigo_producto, cantidad):
        self.id_usuario = id_usuario
        self.codigo_producto = codigo_producto
        self.cantidad = int(cantidad)

    def to_dict(self):
        return {
            "id_usuario": self.id_usuario,
            "codigo_producto": self.codigo_producto,
            "cantidad": self.cantidad
        }

    @staticmethod
    def from_dict(data):
        return Venta(data["id_usuario"], data["codigo_producto"], data["cantidad"])

    def __str__(self):
        return f"Cliente ID: {self.id_usuario} - Producto: {self.codigo_producto} (x{self.cantidad})"