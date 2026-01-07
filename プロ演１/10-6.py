numbers = [4,2,7,1,8,3,6] 
x = int(input("リストから探す数値を入力してください：")) 
for index in range(len(numbers)):
    if numbers[index] == x:
        print("True.Indexは"+str(index))
        break
    if index == len(numbers)-1:
        print("False")