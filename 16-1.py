chars = "abcdefghijklmnopqrstuvwxyz .,-"

secret_text = """qdq-gi.q-a ziatmxxitmdqibtqi-ustbi ri.qmoqrcxi.qbubu zir -ibtqi-qpqaai ripmymsqkir -ibtqi-qy dmxi ri.cnxuoi rruoumxakir -
ibtqiqzmobyqzbkii-q.qmxi -imyqzpyqzbi rixmeaki -puzmzoqai -i-qscxmbu
zaimzpir -i btq-iymbbq-a;iz -iatmxximzgi.q-a zinqiuzimzgiemgipuaouyuzmbqpimsmuzabir -ia. za -uzsiacotiimi.qbubu zj"""

def decrypt(data, offset):
    result = []
    for c in data:
        if c in chars:
            pos = chars.index(c)
            result.append(chars[(pos - offset) % len(chars)])
        else:
            result.append(c)
    return "".join(result)

for k in range(len(chars)):
    message = decrypt(secret_text, k)
    if "person" in message:
        print(message)
        break
