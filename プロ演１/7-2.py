print("勇者の攻撃力とガーゴイルのHP、守備力を入力してください。")
attack=int(input("勇者の攻撃力:"))
hp=int(input("ガーゴイルのHP:"))
sheild=int(input("ガーゴイルの守備力:"))
while hp > 0:
    a=attack-sheild
    print("ガーゴイルに"+str(a)+"のダメージを与えた！")
    hp=hp-a
    print("ガーゴイルのHP:"+str(hp))
print("ガーゴイルをたおした！")