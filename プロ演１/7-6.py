sum = 0 
number = int(input("数値を入力してください："))
while number!=0:
    a=number%10
    sum=sum+a
    number=number//10
print("各桁の合計は：", sum) 