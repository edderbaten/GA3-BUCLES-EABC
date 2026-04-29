# Edder Alberto Baten C EABC
from colorama import init, Fore, Back, Style
import pyfiglet

titulo = pyfiglet.figlet_format("EDDER BATEN")

init()


print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")


while True:
    frase = input("Introduce algo: ")
    if frase == "salir":
        break
    print(frase)
