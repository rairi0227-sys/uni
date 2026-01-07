print("1 から10までの数値をループし、現在の値、1つ前の値、それらの合計値を表⽰する")
sum=0
for i in range(1,10):
    sum=i+i-1
    print("現在の値："+str(i)+" 1つ前の値："+str(i-1)+" 合計値"+str(sum))
    
