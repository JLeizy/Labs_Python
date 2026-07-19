""" Задание 9.92,страница 115
Дано предложение. Все его символы, стоящие на четных местах, заменить на букву ы. """

predlozhenie = input("Введите произвольное предложение")
print(predlozhenie)

pred2 = ""

for i in range(len(predlozhenie)):
    if (i+1) % 2 == 0:
        pred2 += "ы"
    else:
        pred2 +=predlozhenie[i]
print("Итоговое: ", pred2)