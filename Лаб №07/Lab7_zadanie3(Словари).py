"""Напишите программу, которая подсчитывает количество единиц товаров,
приобретенных покупателями онлайн-магазина. На вход программе подается
число n – количество записей о покупках, а затем n строк вида «Покупатель Товар
Количество». Для каждого покупателя программа должна выводить список
покупок."""

n = int(input("Введите количесвто записей о покупках: "))

pokupki = {}

print("Введите записи о покупках, а именно: Имя Товар Количество")

for i in range(n):
    data = input().split()

    while len(data) != 3:
        print("Вы ввели некорректно записи о покупках, укажите Имя Товар Количество")
        data = input().split()

    pokupatel = data[0]
    tovar = data[1]
    kolichestvo = data[2]

    if pokupatel not in pokupki:
        pokupki[pokupatel] = []

    pokupki[pokupatel].append((tovar, kolichestvo))

print("Список покупок по покупателям:")
for pokupatel in pokupki:
    print(pokupatel)
    for tovar, kolichestvo in pokupki[pokupatel]:
        print(tovar, kolichestvo)