srt = input("Введите элементы кортежа")
element = srt.split()
my_tuple = tuple(map(int, element))

znachenie = int(input("Введите значение для удаление:"))

result = ()
f = False

for num in my_tuple:
    if num == znachenie and not f:
        f = True
    else:
        result += (num,)

print("Результат:", result)