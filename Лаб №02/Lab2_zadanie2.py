a = int(input("Введите ваше двухзначное число "))
print(a)

desyatki = a // 10
edenitsy = a % 10

if (desyatki == 3 or edenitsy == 3) and (desyatki == 7 or edenitsy == 7):
    print ("В двухзначное число входят цифры 3 и 7")
else:
    print("В двухзначное число не входят цифры 3 и 7")

if ((desyatki == 4 or edenitsy == 4) and (desyatki == 8 or edenitsy == 8)) or (desyatki == 9 or edenitsy == 9):
    print("В двухзначное число входят цифры 4 и 8 или цифра 9")
else:
    print("В двухзначное число не входят цифры 4 и 8 или цифра 9")
