medical_herb=int(input("道具屋「薬草（8G）をいくつ買いますか？」:"))
antidotal_herb=int(input("道具屋「 毒消し(12G)をいくつ買いますか？」: "))
multi=int(input("道具屋 「 万能薬(50G)をいくつ買いますか？」:"))
sum=8*medical_herb+12*antidotal_herb+50*multi
print("道具屋 「 薬草",medical_herb,"個、毒消し",antidotal_herb,"個、万能薬",multi,"個ですね。合計で",sum,"Gになります。」")