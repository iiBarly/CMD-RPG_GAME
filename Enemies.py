from Character import Enemy 


def Create_Zombie():
    return Enemy(name="Zombie",hp=16,max_damage=4,drops=[("rotten flesh",1,1,5),("iron",0.20,1,2)])

def Create_Spider():  
    return Enemy(name="Spider",hp=11,max_damage=6,drops=[("string",1,1,5),("spider eye",0.75,1,2)])

def Create_Enderman():
    return Enemy(name="Enderman",hp=25,max_damage=10,drops=[("EnderPearl",0.70,1,3)])

def Create_Evoker():
    return Enemy(name="Evoker",hp=19,max_damage=14,drops=[("Emerald",0.90,1,4),("Totem of Undying",0.80,1,1)])

def Create_Dragon():
    return Enemy(name="Dragon",hp=70,max_damage=20,drops=[("Dragon_Egg",1,1,1)])

def Create_Warden():
    return Enemy(name="Warden",hp=50,max_damage=25,drops=[("sculk catalyst",1,1,1)])

