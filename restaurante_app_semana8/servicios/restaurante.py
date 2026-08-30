from typing import List
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self) -> None:
        # Usamos una sola lista para productos y bebidas aplicando LSP
        self.productos: List[Producto] = []
        self.clientes: List[Cliente] = []

    def registrar_producto(self, nuevo_producto: Producto) -> bool:
        # Validación para que no se repitan códigos
        if any(p.codigo == nuevo_producto.codigo for p in self.productos):
            return False
        self.productos.append(nuevo_producto)
        return True

    def registrar_cliente(self, nuevo_cliente: Cliente) -> bool:
        # Validación para que no se dupliquen cédulas/IDs
        if any(c.identificacion == nuevo_cliente.identificacion for c in self.clientes):
            return False
        self.clientes.append(nuevo_cliente)
        return True

    def listar_todos_los_productos(self) -> List[Producto]:
        return self.productos

    def listar_todos_los_clientes(self) -> List[Cliente]:
        return self.clientes