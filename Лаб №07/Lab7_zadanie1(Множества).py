""" Кубики
Таня и Коля любят играть в разноцветные кубики. У каждого из детей свой
набор кубиков и в каждом наборе все они различаются по цвету. Детям стало
интересно, сколько существуют таких цветов, что кубики каждого цвета есть и
в наборе Тани, и в наборе Коли. Для этого они пронумеровали все цвета
случайными целыми числами в пределах от 0 до 10⁹. Что делать дальше они
не знают. Помогите детям решить задачу.
На вход подаются числа N и M — это количество кубиков у Тани и Коли
соответственно. Дальше идут N строк с номерами цветов кубиков Тани. В
последних M строках записаны номера цветов кубиков Коли.
Нужно сначала вывести количество, а потом номера цветов кубиков, цвета
которых есть в обоих наборах. Далее вывести количество и номера цветов,
которые остались у Тани, а затем количество и номера остальных цветов у
Коли. Все наборы выводимых цветов необходимо отсортировать по
возрастанию. """

n = int(input("Сколько кубиков у Тани?"))
m = int(input("Сколько кубиков у Коли?"))

tanya = set()
kolya = set()

for i in range(n):
    color = int(input("Введите номера цветов кубиков Тани:"))
    tanya.add(color)

for i in range(m):
    color = int(input("Введите номера цветов кубиков Коли:"))
    kolya.add(color)

obshie_cveta = tanya & kolya
tolko_tanye = tanya - kolya
tolko_kolya = kolya - tanya

obshie_cveta_spisok = sorted(obshie_cveta)
tolko_tanye_spisok = sorted(tolko_tanye)
tolko_kolya_spisok = sorted(tolko_kolya)

print("Результаты:")

print("Цвета которые есть у обоих:")
print(len(obshie_cveta_spisok))
for color in obshie_cveta_spisok:
    print(color)

print("Цвета только у Тани:")
print(len(tolko_tanye_spisok))
for color in tolko_tanye_spisok:
    print(color)

print("Цвета только у Коли:")
print(len(tolko_kolya_spisok))
for color in tolko_kolya_spisok:
    print(color)

