class Venta:
    def __init__(self, id_venta: str, id_usuario: str, codigo_producto: str, cantidad: int, total: float):
        self.id_venta = id_venta
        self.id_usuario = id_usuario
        self.codigo_producto = codigo_producto
        self.cantidad = cantidad
        self.total = total

    def to_dict(self) -> dict:
        return {
            "id_venta": self.id_venta,
            "id_usuario": self.id_usuario,
            "codigo_producto": self.codigo_producto,
            "cantidad": self.cantidad,
            "total": self.total
        }

    @staticmethod
    def from_dict(datos: dict) -> "Venta":
        return Venta(
            id_venta=str(datos.get("id_venta", "")),
            id_usuario=str(datos.get("id_usuario", "")),
            codigo_producto=str(datos.get("codigo_producto", "")),
            cantidad=int(datos.get("cantidad", 0)),
            total=float(datos.get("total", 0.0))
        )

    def __str__(self) -> str:
        # Usa return para enviar el texto al print() de main.py
        return f"Venta ID: {self.id_venta} | Usuario: {self.id_usuario} | Producto: {self.codigo_producto} | Cantidad: {self.cantidad} | Total: ${self.total:.2f}"

