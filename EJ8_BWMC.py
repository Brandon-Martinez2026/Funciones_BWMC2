# Funciones en Python
# BWMC
# Importaciones
import pyfiglet
from rich.console import Console

# Texto
titulo = pyfiglet.figlet_format("Brandon")
from colorama import init, Fore, Style

init()
print(Fore.BLUE + titulo + Style.RESET_ALL)
console = Console()
# Incializar lista
inventario = []
print("🪚 Bienvenido al sistema de Ferreteria")
# Iniciar bucle
while True:
    # mostrar inventario
    print("\nSeleccione una opcion: ")
    print("1️⃣ Agregar un producto")
    print("2️⃣ Eliminar un producto")
    print("3️⃣ Mostrar inventario")
    print("4️⃣ Salir")
    # solicitar la opcion
    opcion = int(input("Ingresa la opcion que deseas: "))
    # Opcion 1
    if opcion == 1:
        nuevo_producto = input("🧰 Ingresa el nombre del nuevo producto: ").strip()
        inventario.append(nuevo_producto)
        print(f"✅ producto ", nuevo_producto, " ha sido agregado exitosamente")
    # Opcion 2
    elif opcion == 2:
        eliminar_producto = input("Ingrese el nombre del producto a eliminar")
        if eliminar_producto in inventario:
            inventario.remove(eliminar_producto)
            print(f"🚮 producto '{eliminar_producto}'eliminado del inventario.")
        else:
            print("⚠️ Error el producto no se encuentra en el inventario")
    elif opcion == 3:
        if len(inventario) == 0:
            print("El inventario se encuentra vacio")
        else:
            print("\n🛠️ inventario de la ferreteria: ")
            for idx, producto in enumerate(inventario, start=1):
                print(f"{idx}. {producto}")
    elif opcion == 4:
        print("Gracias por usar el sistema 👋")
        break
    else:
        print("⚠️ Error opcion incorrecta")
