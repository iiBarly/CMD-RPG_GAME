import ClearTerminal as ct
from colorama import Fore, Style
import Enemies as enm
import Character as ch
import combat 
import random

while True: 
    red = Fore.RED # red color
    green = Fore.GREEN # green ccolor
    lightgreen = Fore.LIGHTGREEN_EX #lightgreeen color
    lightyellow = Fore.LIGHTYELLOW_EX#light yeloow color 
    ColorReset = Style.RESET_ALL # to reset color 
    ct.clear() #To clear screen
    while True:
        print(Fore.CYAN+"RPG V1:"+Style.RESET_ALL)
        choice = int(input("1) Take Fight \n2) quit\n--> "))
        if(choice==1 or choice==2):
            break

    ct.clear() #To clear screen
    player = ch.Character("Steve",hp=20,max_damage=11)
    if(choice==1):

        Difficulty = input(f"Choose Difficulty:\n{lightgreen}-Easy{ColorReset}\n{lightyellow}-Medium{ColorReset}\n{red}-Hard{ColorReset}\n--> ").lower()

        if(Difficulty == "easy"):

            ct.clear() #To clear screen

            if(random.randint(1,2) == 1):
                enemy = enm.Create_Zombie()
                print(f"{green}{player.name}{ColorReset} is fighting a {red}{enemy.name}{ColorReset}\n")

                combat.fight(player, enemy)       
                      
            else:
                enemy = enm.Create_Spider()
                print(f"{green}{player.name}{ColorReset} is fighting a {red}{enemy.name}{ColorReset}\n")
        
                combat.fight(player,enemy)      

        elif (Difficulty == "medium") :

            ct.clear()#To cleear screen

            if(random.randint(1,2) == 1):
                enemy= enm.Create_Enderman()
                print(f"{green}{player.name}{ColorReset} is fighting an {red}{enemy.name}{ColorReset}\n")
                combat.fight(player,enemy)
            else:
                enemy = enm.Create_Evoker()
                print(f"{green}{player.name}{ColorReset} is fighting an {red}{enemy.name}{ColorReset}\n")
                combat.fight(player,enemy)

        elif (Difficulty == "hard"):

            ct.clear()#To clear screen

            if(random.randint(1,2) == 1):
                enemy= enm.Create_Dragon()
                print(f"{green}{player.name}{ColorReset} is fighting a {red}{enemy.name}{ColorReset}\n")
                combat.fight(player,enemy)
            else:

                enemy= enm.Create_Warden()
                print(f"{green}{player.name}{ColorReset} is fighting a {red}{enemy.name}{ColorReset}\n")
                combat.fight(player,enemy)
                

    elif(choice == 2):
        print("Bye") 
        break   
    if(input("\nPress enter to continue: ")==""):
        continue
    