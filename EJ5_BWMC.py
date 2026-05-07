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
# funcion para mostrar la lista de tareas asignadas
def tareas(t1,t2,t3,t4):
    resumen = "📅 Tareas asignadas:\n- " + t1 + "\n- " + t2 + "\n- " + t3 + "\n- " + t4
    return resumen
# Solicitar las cuatro tareas
tarea1 = input("👻 Ingresa tarea 1: ")
tarea2 = input("👻 Ingresa tarea 2: ")
tarea3 = input("👻 Ingresa tarea 3: ")
tarea4 = input("👻 Ingresa tarea 4: ")
#resultado de la funcion
resultado = tareas(tarea1,tarea2,tarea3,tarea4)
#Mostrar la impresion
print("Resumen de tareas:\n"+resultado)