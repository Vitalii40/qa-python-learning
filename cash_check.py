cash = int(input("Выдача наличных: "))
if cash >= 100 and cash <= 5000 and cash % 100 == 0:
    print("Выдача наличных")
else:
    print("Отказ")    