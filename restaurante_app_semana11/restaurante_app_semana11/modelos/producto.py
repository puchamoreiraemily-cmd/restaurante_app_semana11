class Producto:
    def __init__(self, codigo, nombre, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = float(precio)

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "precio": self.precio
        }

    @staticmethod
    def from_dict(data):
        return Producto(data["codigo"], data["nombre"], data["precio"])

    def __str__(self):
        return f"Codigo: {self.codigo} | Producto: {self.nombre} | Precio: ${self.precio:.2f}"