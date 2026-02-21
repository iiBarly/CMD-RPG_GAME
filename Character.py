import random

class Character():

    def __init__(self,name,hp,max_damage):
        self.name = name
        self.hp = hp
        self.max_damage = max_damage


    def isAlive(self):
        return self.hp>0

    def TakeDamage(self,Dmg_Amount):
        self.hp -= Dmg_Amount
    

class Enemy(Character):
    def __init__(self,name,hp,max_damage,drops):
        super().__init__(name,hp,max_damage)
        self.drops = drops

