""" Задание #3, страница 47
Дано натуральное число n. Среди чисел 1, 2, ... , n найти все такие, запись
которых совпадает с последними цифрами записи их квадрата. """

import math

n = int(input("Введите натуральное число"))

i = 1
while i <= n:
    kvadrat = math.pow(i,2)

    temp = i
    count = 0

    while temp > 0:
        temp = temp // 10
        count += 1

    del_last_number = 10 ** count

    last_del = kvadrat % del_last_number

    if i == last_del:
        print(f"Число {i} подходит: {i}² = {kvadrat}")

    i += 1

