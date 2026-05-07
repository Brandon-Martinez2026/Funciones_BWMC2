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
menu = []
print("📋 Bienvenido al sistema de menu")
# Iniciar bucle
while True:
    # mostrar menu
    print("\nSeleccione una opcion: ")
    print("1️⃣ Agregar un plato")
    print("2️⃣ Eliminar un plato")
    print("3️⃣ Mostrar menu")
    print("4️⃣ Salir")
    # solicitar la opcion
    opcion = int(input("Ingresa la opcion que deseas: "))
# Opcion 1
    if opcion == 1:
        nuevo_plato = input("🥐 Ingresa el nombre del nuevo plato: ").strip()
        menu.append(nuevo_plato)
        print(f"✅ Plato ",nuevo_plato," ha sido agregado exitosamente")
    # Opcion 2
    elif opcion == 2:
        eliminar_plato = input("Ingrese el nombre del plato a eliminar")
        if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            print(f"🚮 Plato '{eliminar_plato}'eliminado del menu.")
        else:
            print("⚠️ Error el plato no se encuentra en el menu")
    elif opcion == 3:
        if len(menu) == 0:
            print("El menu se encuentra vacio")
        else:
            print("\n🍽️Menu del restaurante: ")
            for idx,plato in enumerate(menu,start=1):
                print(f"{idx}. {plato}")
    elif opcion == 4:
        print("Gracias por usar el sistema 👋")
        break
    else:
        print("⚠️ Error opcion incorrecta")