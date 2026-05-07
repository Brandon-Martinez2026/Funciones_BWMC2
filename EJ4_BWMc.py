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
#Funcion para crear correos
def generar_correo(nombre,apellido,dominio):
    #Convertir todo a minusculas y concatenar
    correo= nombre.lower()+apellido.lower()+"@"+dominio.lower()
    return correo
#solicitar datos
nombre=input("🤖 Ingresa tu nombre: ")
apellido = input("👻 Ingresa tu apellido: ")
dominio = input("Ingresa el dominio deseado (Ej: motito.com): ")
#generar correo con la funcion
correo_f= generar_correo(nombre,apellido,dominio)
#Mostrar resultado
print("COrreo institucional es: ",correo_f)