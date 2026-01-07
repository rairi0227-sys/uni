def multiplication_or_sum(num1,num2):
    if num1*num2>1000:
        return num1+num2
    else:
        return num1*num2
num1=int(input("1つ目の数字："))
num2=int(input("2つ目の数字："))
result=multiplication_or_sum(num1,num2)
print("結果は",result)