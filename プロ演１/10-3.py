map = [ 
0, 0, 0, 0, 0, 0, 0,  
0, 1, 2, 0, 0, 0, 0,  
0, 2, 0, 0, 0, 0, 2,  
0, 0, 0, 0, 0, 2, 1,  
0, 0, 0, 0, 0, 0, 2,  
0, 0, 2, 1, 2, 0, 0,  
0, 0, 0, 0, 2, 0, 0,  
0, 0, 0, 0, 2, 0, 0,  
0, 0, 0, 0, 1, 2, 0, 
] 
print("-------") 
for i in range(0, 7*9, 1): 
    if(map[i] == 0): 
        print(" ", end="") 
    elif(map[i] == 1):
        print("*",end = "")
    else:
        print("x",end = "")
    if((i+1)%7 == 0): 
        print("")
print("-------") 
print("どこを調べますか？") 
x = int(input("横の座標（0 から6まで）：")) 
y = int(input("縦の座標（0 から 8まで）：")) 
print("勇者は(" + str(x) + ", " + str(y)+ ")を調べた。")
place = 7*y+x
if map[place] == 0:
    print("しかし何も見つからなかった。")
elif map[place] == 1:
    print("なんと小さな宝石を見つけた！")
else:
    print("グールが現れた！")