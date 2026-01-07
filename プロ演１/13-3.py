print("勇者はエンカウントしたモンスターを見てみた。") 
monsters = { } #モンスターの名前とエンカウント数を読み込む辞書を初期化 
with open("encount.txt", "r", encoding="utf_8") as file:
    for line in file:
        line2=line.rstrip("\n")
        result=line2.split(" ")
        monsters[result[0]]=result[1]
for name, counts in monsters.items(): 
    print("{} {}".format(name, counts)) 
maxcounts = 0 #最も多いエンカウント数を代入するための変数を初期化 
maxname = "" #最も多くエンカウントしたモンスターの名前を代入する変数を初期化 
for name, counts in monsters.items(): 
    if int(maxcounts) < int(counts): 
        maxname = name 
        maxcounts = counts 
print("最もエンカウント数が多いのは{}で{}回だった！".format(maxname, maxcounts))