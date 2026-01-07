defenses = [46, 37, 88, 21, 17] #コカトリスの魔法防御力 
print("魔法使いの魔力を入力してください。") 
offense = int(input("魔法使いの魔力：")) 
for index in range(1, len(defenses)+1, 1):
    print("コカトリス"+str(index+1)+"が現れた！")
print("魔法使いはブリザードを唱えた！")
for index in range(len(defenses)):
    damage=offense-defenses[index]
    if damage<=0:
        print("コカトリス"+str(index+1)+"はダメージを受け付けない！")
    else:
        print("コカトリス"+str(index+1)+"に"+str(damage)+"を与えた！")