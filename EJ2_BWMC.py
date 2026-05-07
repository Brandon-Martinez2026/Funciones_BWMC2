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
# Conctenar proyectos en una cadena
def concat_proyectos(p1,p2,p3):
    resultado = p1+" | "+ p2 + " | "+ p3
    return resultado
# solicitar los proyectos
proyecto1=input("😎 Proyecto 1: ")
proyecto2 = input("🫡 Proyecto 1: ")
proyecto3 = input("😶‍🌫️ Proyecto 1: ")
#Llamar la funcion
lista = concat_proyectos(proyecto1,proyecto2,proyecto3)
#Mostrar el resultado
print("✅ Proyectos activos ",)