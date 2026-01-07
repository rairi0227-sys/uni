def fire(magic,shield):
    damage=magic-shield
    return damage
print("魔法使いの魔力とゴーレムのHP、魔法防御力を入力してください。") 
offense = int(input("魔法使いの魔力：")) 
hp = int(input("ゴーレムの HP：")) 
defense = int(input("ゴーレムの魔法防御力："))

while hp>=0:
    judge=int(input("[0]魔法/[1]にげる:"))
    if judge==0:
        print("魔法使いはファイアを唱えた！")
        attack=fire(offense,defense)
        hp=hp-attack
        print("ゴーレムに"+str(attack)+"のダメージを与えた！")
        print("ゴーレムのHP："+str(hp))
print("ゴーレムをたおした！")