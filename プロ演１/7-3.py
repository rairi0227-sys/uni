print("勇者の攻撃力とゴーレムのHP、守備力を入力してください。") 
offense = int(input("勇者の攻撃力：")) 
hp = int(input("ゴーレムの HP：")) 
defense = int(input("ゴーレムの守備力：")) 
while hp > 0:
    jugde=int(input("[0]たたかう/[1]にげる："))
    if jugde==1:
        break
    elif jugde==0:
        a=offense-defense
        print("ゴーレムに"+str(a)+"のダメージを与えた！")
        hp=hp-a
        print("ゴーレムのHP："+str(hp))
if(hp <= 0): 
    print("ゴーレムをたおした！") 
else: 
    print("勇者は逃げ出した！") 