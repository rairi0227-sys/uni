number = int(input("数値を入力してください:"))
if number%5==0 and number%7==0:
    print(number,"は5と7の公倍数です")
else:
    print(number,"は公倍数ではありません")