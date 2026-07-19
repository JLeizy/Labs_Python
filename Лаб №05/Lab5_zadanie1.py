#В одномерном числовом массиве D длиной n вычислить сумму элементов с нечетными индексами.
#Вывести на экран массив D, полученную сумму.
from random import randint

n = int(input("Введите количество элементов массива "))
print(n)

D = [randint(1, 100) for i in range(n)]
print("Ваш массив", D)

sum = 0

for i in range(n):
    if i % 2 != 0:
        sum += D[i]

print("Сумма:", sum)