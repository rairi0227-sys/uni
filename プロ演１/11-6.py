def remove_chars(word, n): 
    return word[n:]
print("0番目からn番目までの文字列を削除します")
input_chars=input("文字列を入力してください：")
input_n=int(input("nの値を入力してください："))
print("元の文字列："+input_chars)
remove_chars(input_chars,input_n)
print("削除された後の文字列",remove_chars(input_chars,input_n))