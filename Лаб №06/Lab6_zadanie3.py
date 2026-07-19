srt = input("Введите элементы кортежа")
element = srt.split()
my_tuple = tuple(map(int, element))

result = ()

for num in my_tuple:
    if num in result:
        temp = ()
        for i in result:
            if i != num:
                temp += (i,)
        result = temp
    result += (num,)

result = result[::-1]
print("Результат:", result)