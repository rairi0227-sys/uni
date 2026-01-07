a=int(input("数値を入力してください:"))
for i in range (a):
    for j in range(i+1):
        print(str(j+1),end=" ")
        j+=1
    print()
    i+=1