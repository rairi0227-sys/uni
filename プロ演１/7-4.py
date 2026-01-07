print("勇者の最大HPと現在のHPを入力してください。") 
max_hp = int(input("勇者の最大 HP：")) 
hp = int(input("現在の HP："))
while hp < max_hp:
    print("僧侶はホイミを唱えた")
    hp=hp+8
    if hp > max_hp:
        hp=max_hp
    print("勇者のHPが"+str(hp)+"になった")