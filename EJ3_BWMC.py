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
#Calculo del pago
def pagot(horas,tarifa):
    total = horas*tarifa
    return total
#Pedir las horas
horas = float(input("🤑 Ingrese las horas: "))
#Pedir tarifa
tarifa= float(input("💵 Ingresa la tarifa: "))
#Llamar la funcion
pago = pagot(horas,tarifa)
#Impresion
print("🏦 El pago total es de : Q",pago)