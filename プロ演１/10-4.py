def heal(hps):
    for index in range(len(hps)):
        hps[index]=hps[index]+80
    return hps
hps = [0,0,0,0]
for index in range(len(hps)):
    hps[index]=int(input("プレイヤ"+str(index+1)+"のHP："))
print("僧侶はヒールを唱えた！") 
heal(hps) 
for index in range(len(hps)):
    print("プレイヤ"+str(index+1)+"のHPが80回復した！")
for index in range(len(hps)):
    print("プレイヤ"+str(index+1)+"の HP："+str(hps[index]))