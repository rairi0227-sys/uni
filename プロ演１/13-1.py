print("勇者たちはウッドパルナの村についた。") 
answer = int(input("ゲームをセーブしますか。はい->1、いいえ->0：")) 
if answer == 1:
    with open("test.txt","w",encoding="utf_8") as file:
        file.write("ウッドパルナの村")
elif answer==0:
    print("勇者たちは次の村へ向かった。")
