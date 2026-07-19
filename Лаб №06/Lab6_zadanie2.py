from random import randint

srt = input("Введите элементы кортежа")
element = srt.split()
my_tuple = tuple(map(int, element))

x = randint(0, 9)

print("Кортеж:",my_tuple)
print("Случайное число:", x)

if x not in my_tuple:
    result = ()
else:
    first = my_tuple.index(x)

    if x in my_tuple[first + 1:]:
        second = my_tuple.index(x, first + 1)
        result = my_tuple[first:second + 1]
    else:
        result = my_tuple[first:]

print("Результат:", result)