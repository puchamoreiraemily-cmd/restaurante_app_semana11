from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def menu() -> None:
    print("\n" + "="*40)
    print("        SISTEMA DE RESTAURANTE")
    print("="*40)
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("-"*40)
    print("4. Listar productos")
    print("5. Listar clientes")
    print("-"*40)
    print("6. Salir")

def main() -> None:
    controlador = Restaurante()

    while True:
        menu()
        opcion = input("Elige una opción (1-6): ").strip()

        if opcion == "1":
            cod = input("Código: ").strip()
            nom = input("Nombre: ").strip()
            cat = input("Categoría: ").strip()
            try:
                pre = float(input("Precio: "))
                prod = Producto(cod, nom, cat, pre)
                if controlador.registrar_producto(prod):
                    print("¡Producto guardado exitosamente!")
                else:
                    print("Error: Ese código ya está registrado.")
            except ValueError:
                print("Error: El precio debe ser un número válido.")

        elif opcion == "2":
            cod = input("Código de la bebida: ").strip()
            nom = input("Nombre de la bebida: ").strip()
            try:
                pre = float(input("Precio: "))
                tam = input("Tamaño / Envase (ej: 400ml): ").strip()
                beb = Bebida(cod, nom, "Bebida", pre, tam)
                if controlador.registrar_producto(beb):
                    print("¡Bebida guardada exitosamente!")
                else:
                    print("Error: Ese código de bebida ya existe.")
            except ValueError:
                print("Error: El precio debe ser un número válido.")

        elif opcion == "3":
            ide = input("Identificación/DNI: ").strip()
            nom = input("Nombre completo: ").strip()
            cor = input("Correo electrónico: ").strip()
            cli = Cliente(ide, nom, cor)
            if controlador.registrar_cliente(cli):
                print("¡Cliente registrado con éxito!")
            else:
                print("Error: Esa identificación ya existe.")

        elif opcion == "4":
            lista_p = controlador.listar_todos_los_productos()
            if not lista_p:
                print("\nNo hay productos en el sistema.")
            else:
                print("\n--- PRODUCTOS Y BEBIDAS REGISTRADOS ---")
                # Llamada polimórfica sin hacer ifs raros de tipo de objeto
                for p in lista_p:
                    print(p.mostrar_informacion())

        elif opcion == "5":
            lista_c = controlador.listar_todos_los_clientes()
            if not lista_c:
                print("\nNo hay clientes en el sistema.")
            else:
                print("\n--- LISTA DE CLIENTES ---")
                for c in lista_c:
                    print(c.mostrar_informacion())

        elif opcion == "6":
            print("Cerrando el sistema del restaurante. ¡Adiós!")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()