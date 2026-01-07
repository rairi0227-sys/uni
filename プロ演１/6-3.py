print("     |Lv 1  Lv 2  Lv 3  Lv 4  Lv 5  Lv 6  Lv 7  Lv 8  Lv 9  Lv 10") 
print("-----+-----------------------------------------------------------") 
for j in range(1, 11):
    print("lv",j,"|",end="")
    for i in range(1,11):
        if j-i>=2:
            print("S",end=" ")
        elif j>i:
            print("A",end=" ")
        elif j==i:
            print("B",end=" ")
        elif i-j==2:
            print("B",end=" ")
        else:
            print("C",end=" ")
    print()
