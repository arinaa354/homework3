import colorama
from colorama import init
init()

from colorama import Fore, Back, Style
print(Fore.YELLOW + ":Жовтий текст")
print(Back.BLUE, Fore.RED + "Червоний текст" )
print(Style.BRIGHT + "Яскравий текст" + Style.RESET_ALL)

#коментар до найважливіших атрибутів та методів
#Fore це клас який містить в собі кольори тексту, типо RED або BLUE
#Back це клас що містить у собі кольори фону, такі як GREEN чи BLACK
#Style це клас що містить у собі стиль тексту, до прикладу BRIGHT або ж RESET_ALL
#Init це функція яка автоматично запускає colorama