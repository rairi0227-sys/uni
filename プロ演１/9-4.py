import random
def critical_strike():
    rand=random.randint(0,3)
    if rand==0:
        print("かいしんのいちげき！")
        print("ドラゴンをたおした！")
    else:
        print("こうげきにしっぱいした！")
        print("ゆうしゃたちはぜんめつした...")
print("勇者の前にドラゴンが現れた")
judge=int(input("[0]にげる/[1]こうげき："))
if judge==0:
    print("にげられない！")
    print("ゆうしゃたちはぜんめつした...")
else:
    critical_strike()