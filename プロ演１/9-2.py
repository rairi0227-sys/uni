def synthesize(a,b):                              #関数synthesizeを定義する
    if a<b:                                       #2つ目の数字のほうが大きければ入れ替え
        a,b=b,a
    offence3=a*1.2+b*1.0                          #合成の剣の計算
    return offence3                               #計算した値を返す

print("金の剣と銀の剣の攻撃力を入力してください。")   #元の剣の攻撃力を入力
offence1=int(input("金の剣の攻撃力："))
offence2=int(input("銀の剣の攻撃力："))
print("勇者は金の剣と銀の剣を合成の箱に入れた。")
offence3=synthesize(offence1,offence2,)           #入力した値を引数として関数synthesizeを呼び出す
print("合成の剣を手に入れた！")
print("合成の剣の攻撃力："+str(int(offence3)))