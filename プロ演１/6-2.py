print("勇者の攻撃力とオークの守備力を入力してください。") 
attack=int(input("勇者の攻撃力："))
shield=int(input("オークの守備力："))
n=int(input("何回攻撃しますか？："))
damage=attack-shield
print("勇者はオークに疾風の如く斬りかかった！")
for i in range(n):
    print("勇者の攻撃！")
    print("オークに"+str(damage)+"のダメージを与えた！")
print(str(n)+"回の攻撃でオークに合計"+str(damage*n)+"のダメージを与えた！")