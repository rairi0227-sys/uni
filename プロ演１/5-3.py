print("勇者の攻撃力とゴブリンのHP、守備力を入力してください。")
a=int(input("勇者の攻撃力:"))
b=int(input("ゴブリンのHP:"))
c=int(input("ゴブリンの守備力:"))
print("勇者の攻撃！") 
d=a-c
e=b+(c-a)
print("ゴブリンに"+str(d)+"のダメージを与えた！")
if e<=0:
    print("ゴブリンをたおした！")
else:
    print("ゴブリンのHP:"+str(e))