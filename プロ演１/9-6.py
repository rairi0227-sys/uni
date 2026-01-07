def compare(u1,u2):            #勇者と村人の出した手を比べる関数compareを定義する
    if u1==u2:                 #すべての場合を考える　例：u1=1(グー)に固定し,u2=2,3のそれぞれの場合を出力
        print("あいこ")
    else:
        if u1==1:
            if u2==2:
                print("勇者のグーの勝ち")
            else:
                print("村人のパーの勝ち")
        elif u1==2:
            if u2==1:
                print("村人のグーの勝ち")
            else:
                print("勇者のチョキの勝ち")
        elif u1==3:
            if u2==1:
                print("勇者のパーの勝ち")
            else:
                print("村人のチョキの勝ち")

import random                 #乱数を出力する関数randomを呼び出す
user1=int(input("勇者の手を入力してください.グーは1,チョキは2,パーは3："))
user2=random.randint(0,30)    #0~30の乱数
if user2>20:                  #0~10の時グー、11~20の時チョキ、21~30の時パー
    user2=3
elif user2>10:
    user2=2
else:
    user2=1

print(compare(user1,user2))   #勇者と村人の出した手を引数として関数compareに渡して出力