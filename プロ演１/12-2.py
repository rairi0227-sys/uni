class Monster:
    def __init__(self,name,hp,offense,defense):
        self.name=name
        self.hp=hp
        self.offense=offense
        self.defense=defense

golem=Monster("ゴーレム",256,123,111)
dragon=Monster("ドラゴン",489,131,99)
slime=Monster("スライム",12,11,19)
monsters = [ ] #モンスター図鑑のリストの初期化 
monsters.append(golem) #モンスター図鑑にモンスターを追加 
monsters.append(dragon) 
monsters.append(slime) 
for index in range(len(monsters)): 
    print("{}\t{}\t{}\t{}".format(monsters[index].name,monsters[index].hp,monsters[index].offense,monsters[index].defense))