from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str) -> None:
        # Pasamos los datos heredados a la clase padre
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano: str = tamano

    def mostrar_informacion(self) -> str:
        # Personalizamos la salida agregando el tamaño de la bebida
        return f"[{self.codigo}] {self.nombre} (Bebida) - Tamaño: {self.tamano} -> ${self.precio:.2f}"