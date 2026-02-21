import random 
from colorama import Fore, Style
import Character as ch

def fight(player, enemy):
    red = Fore.RED # red color
    green = Fore.GREEN # green color
    magenta = Fore.MAGENTA # magenta color 
    cyan = Fore.CYAN # cyan cloro
    ColorReset = Style.RESET_ALL # reset the color 
    isDropped = False #To know if any drops has dropped or no 
    p_damage =0 #player damage
    e_damage = 0 #enemy damage
    while(player.hp>0 and enemy.hp>0):
        p_damage = random.randint(1,player.max_damage)
        e_damage = random.randint(1,enemy.max_damage)
        if((enemy.hp - p_damage)<0):
                p_damage = enemy.hp
        enemy.TakeDamage(p_damage)
        print(f"{green}{player.name}{ColorReset} did {green}{p_damage}{ColorReset} damage ({red}{enemy.hp}{ColorReset} remaining)")

        if(enemy.hp>0):
            if((player.hp - e_damage)<0):
                e_damage = player.hp
            player.TakeDamage(e_damage)
        
            print(f"{red}{enemy.name}{ColorReset} did {red}{e_damage}{ColorReset} damage ({green}{player.hp}{ColorReset} remaining)")

    if(player.isAlive()):
        print(f"The {red}{enemy.name}{ColorReset} Died.")
        for rate in enemy.drops:
            if(rate[1]>random.random()):
                MinMaxItem = random.randint(rate[2],rate[3])
                print(f"\nThe {red}{enemy.name}{ColorReset} dropped {magenta}{MinMaxItem}{ColorReset} of {cyan}{rate[0]}{ColorReset}")
                isDropped = True
        if not isDropped:
            print(f"\nThe {red}{enemy.name}{ColorReset} dropped nothing.")               
    else:
        print(f"{green}{player.name}{ColorReset} is died")    


