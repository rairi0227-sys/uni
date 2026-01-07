print("パーティのメンバそれぞれのレベルを入力してください。")
lv1=int(input("勇者のレベル:"))
lv2=int(input("戦士のレベル:"))
lv3=int(input("魔法使いのレベル:"))
lv4=int(input("僧侶のレベル:"))
max=lv1
if max<lv2:
    max=lv2
if max<lv3:
    max=lv3
if max<lv4:
    max=lv4
print("パーティの中で最もレベルの高いメンバのレベルは" + str(max) + "です。") 