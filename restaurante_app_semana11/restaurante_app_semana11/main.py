from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta
from servicios.restaurante import RestauranteServicio

def menu_principal():
    sistema = RestauranteServicio()

    while True:
        print("\n=== SISTEMA DE RESTAURANTE ===")
        print("1. Registrar Producto")
        print("2. Registrar Usuario")
        print("3. Registrar Venta")
        print("4. Ver Lista de Productos")
        print("5. Ver Lista de Usuarios")
        print("6. Ver Lista de Ventas")
        print("7. Salir")
        
        op = input("\nSeleccione una opcion (1-7): ")

        if op == "1":
            print("\n-- NUEVO PRODUCTO --")
            cod = input("Codigo: ")
            nom = input("Nombre: ")
            precio = float(input("Precio: "))
            sistema.agregar_producto(Producto(cod, nom, precio))
            print(">> Producto guardado correctamente.")

        elif op == "2":
            print("\n-- NUEVO USUARIO --")
            uid = input("ID Usuario: ")
            nom = input("Nombre: ")
            email = input("Correo: ")
            sistema.agregar_usuario(Usuario(uid, nom, email))
            print(">> Usuario registrado correctamente.")

        elif op == "3":
            print("\n-- REGISTRAR VENTA --")
            uid = input("ID Cliente: ")
            cod = input("Codigo Producto: ")
            cant = int(input("Cantidad: "))
            sistema.agregar_venta(Venta(uid, cod, cant))
            print(">> Venta registrada correctamente.")

        elif op == "4":
            print("\n--- LISTA DE PRODUCTOS ---")
            if not sistema.productos:
                print("No hay productos registrados.")
            for p in sistema.productos:
                print(p)

        elif op == "5":
            print("\n--- LISTA DE USUARIOS ---")
            if not sistema.usuarios:
                print("No hay usuarios registrados.")
            for u in sistema.usuarios:
                print(u)

        elif op == "6":
            print("\n--- LISTA DE VENTAS ---")
            if not sistema.ventas:
                print("No hay ventas registradas.")
            for v in sistema.ventas:
                print(v)

        elif op == "7":
            print("\nGracias por usar el sistema. ¡Hasta luego!")
            break
        else:
            print("Opcion no valida, intente de nuevo.")

if __name__ == "__main__":
    menu_principal()