class Monster: 
    def __init__(self,name,hp,offense,defense):
        self.hp=hp
        self.name=name
        self.offense=offense
        self.defense=defense
golem=Monster("ゴーレム",256,123,111)
print("名前:{}".format(golem.name))
print("HP:{}".format(golem.hp))
print("攻撃力:{}".format(golem.offense))
print("守備力:{}".format(golem.defense))