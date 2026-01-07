number = int(input("数値を入力：")) #121や12321を入力
print("元の番号", number) #元の数字の控え
original_num = number     
reverse_num = 0 #逆順にした数字を入れる変数.0で初期化

#123-->321
#1の位の数字を取り出すには、10で割ったあまりを用いる
#123/10=12あまり3 あまりを取るには%演算子を用いる
#123-->3をとって、120が余っている
#120/10=12あまり3 この商の部分を残す　12
while number > 0:
    a=number%10
    reverse_num=reverse_num*10+a
    number=number//10
if original_num==reverse_num:
    print("回文")
else:
    print("回文ではない") 