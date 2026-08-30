class Usuario:
    def __init__(self, id_usuario, nombre, correo):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.correo = correo

    def to_dict(self):
        return {
            "id_usuario": self.id_usuario,
            "nombre": self.nombre,
            "correo": self.correo
        }

    @staticmethod
    def from_dict(data):
        return Usuario(data["id_usuario"], data["nombre"], data["correo"])

    def __str__(self):
        return f"ID: {self.id_usuario} | Nombre: {self.nombre} | Email: {self.correo}"
