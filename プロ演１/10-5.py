def first_last_same(numberList):
    print("与えられたリスト：",numberList)
    if numberList[0] == numberList[-1]:
        numbers_jugde = True
    else:
        numbers_jugde = False
    return numbers_jugde
numbers_x = [10, 20, 30, 40, 10] 
print("結果は", first_last_same(numbers_x)) 
numbers_y = [75, 65, 35, 75, 30] 
print("結果は", first_last_same(numbers_y))