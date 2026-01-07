def synthesize(a,b):                               #9-2との違い
    if a<b:                                        #2つの剣の攻撃力を比べて場合分け
        offence3=b*1.2+a*1.0
    else:
        offence3=a*1.2+b*1.0
    return offence3

print("金の剣と銀の剣の攻撃力を入力してください。")
offence1=int(input("金の剣の攻撃力："))
offence2=int(input("銀の剣の攻撃力："))
print("勇者は金の剣と銀の剣を合成の箱に入れた。")
offence3=synthesize(offence1,offence2,)
print("合成の剣を手に入れた！")
print("合成の剣の攻撃力："+str(int(offence3)))