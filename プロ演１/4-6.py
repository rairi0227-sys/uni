import math
a = float(input("AB の長さを入力してください：")) 
b = float(input("BC の長さを入力してください：")) 
c = float(input("CA の長さを入力してください：")) 
d = (a+b+c)/2
e = d*(d-a)*(d-b)*(d-c)
print("三角形の面積：",math.sqrt(e))