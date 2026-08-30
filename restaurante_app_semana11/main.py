import sys
from servicios.restaurante import RestauranteServicio

def mostrar_menu():
    print("\n" + "="*45)
    print("      RESTAURANTE APP - SEMANA 11")
    print("="*45)
    print("1. Registrar Producto (con Stock)")
    print("2. Listar Productos")
    print("3. Registrar Usuario")
    print("4. Listar Usuarios")
    print("5. Realizar Venta")
    print("6. Consultar Ventas por Usuario")
    print("7. Salir")
    print("="*45)

def main():
    servicio = RestauranteServicio()
    OPCIONES_VALIDAS = ("1", "2", "3", "4", "5", "6", "7")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion not in OPCIONES_VALIDAS:
            print("❌ Opción no válida. Intente nuevamente.")
            continue

        if opcion == "1":
            print("\n--- Registrar Producto ---")
            try:
                codigo = input("Código del producto: ").strip()
                nombre = input("Nombre del producto: ").strip()
                precio = float(input("Precio: "))
                stock = int(input("Stock inicial: "))

                if precio <= 0 or stock < 0:
                    print("❌ El precio debe ser mayor a 0 y el stock no puede ser negativo.")
                    continue

                servicio.agregar_producto(codigo, nombre, precio, stock)
                print("✅ Producto registrado e ingresado al inventario con éxito.")
            except ValueError as e:
                print(f"❌ Error de entrada: {e}")

        elif opcion == "2":
            print("\n--- Lista de Productos ---")
            if not servicio.productos:
                print("No hay productos registrados.")
            else:
                for p in servicio.productos:
                    print(p)

        elif opcion == "3":
            print("\n--- Registrar Usuario ---")
            try:
                id_usuario = input("ID de usuario: ").strip()
                nombre = input("Nombre completo: ").strip()
                correo = input("Correo electrónico: ").strip()

                servicio.agregar_usuario(id_usuario, nombre, correo)
                print("✅ Usuario registrado con éxito.")
            except ValueError as e:
                print(f"❌ Error: {e}")

        elif opcion == "4":
            print("\n--- Lista de Usuarios ---")
            if not servicio.usuarios:
                print("No hay usuarios registrados.")
            else:
                for u in servicio.usuarios:
                    print(u)

        elif opcion == "5":
            print("\n--- Realizar Venta ---")
            try:
                id_venta = input("ID único de venta: ").strip()
                id_usuario = input("ID del usuario (cliente): ").strip()
                codigo_producto = input("Código del producto: ").strip()
                cantidad = int(input("Cantidad a comprar: "))

                venta = servicio.realizar_venta(id_venta, id_usuario, codigo_producto, cantidad)
                print(f"✅ Venta procesada con éxito.")
                print(venta)
            except ValueError as e:
                print(f"❌ Error al procesar la venta: {e}")

        elif opcion == "6":
            print("\n--- Consultar Ventas por Usuario ---")
            id_usuario = input("Ingrese el ID del usuario: ").strip()
            ventas_usuario = servicio.obtener_ventas_por_usuario(id_usuario)

            if not ventas_usuario:
                print(f"No se encontraron ventas registradas para el usuario con ID '{id_usuario}'.")
            else:
                print(f"\nHistorial de ventas para el usuario {id_usuario}:")
                for v in ventas_usuario:
                    print(v)

        elif opcion == "7":
            print("\n👋 Guardando datos y saliendo del sistema. ¡Hasta luego!")
            sys.exit()

if __name__ == "__main__":
    main()