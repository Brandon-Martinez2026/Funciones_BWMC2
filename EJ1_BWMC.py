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
# Funcion para calcular horas trabajdas
def Horas_totales(lunes,martes,miercoles,jueves,viernes):
    # Sumas las horas de todos los dias
    total =  lunes+martes+miercoles+jueves+viernes
    return total #Devuelve la suma
# Pedir las horas de cada dia
lunes = float(input("😎 Ingrese las horas del lunes "))
martes = float(input("⌚ Ingrese las horas del lunes "))
miercoles = float(input("🕰️ Ingrese las horas del lunes "))
jueves = float(input("🕧 Ingrese las horas del lunes "))
viernes = float(input("⏳ Ingrese las horas del lunes "))
# Llamar la funcion con datos ingresados
total_semana = Horas_totales(lunes,martes,miercoles,jueves,viernes)
# imprimir los resultados
print("Total de horas 🤑:",total_semana)
