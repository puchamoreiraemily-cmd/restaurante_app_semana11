class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, stock: int):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock  # <-- Nuevo atributo de stock

    def to_dict(self) -> dict:
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock  # <-- Incluido en la conversión a JSON
        }

    @staticmethod
    def from_dict(datos: dict) -> "Producto":
        return Producto(
            codigo=datos["codigo"],
            nombre=datos["nombre"],
            precio=float(datos["precio"]),
            stock=int(datos.get("stock", 0))  # <-- Recupera el stock del JSON (por defecto 0)
        )

    def __str__(self) -> str:
        return f"Código: {self.codigo} | Nombre: {self.nombre} | Precio: ${self.precio:.2f} | Stock: {self.stock}"