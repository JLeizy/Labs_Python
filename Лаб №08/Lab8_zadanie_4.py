def rec_geometry_progression(first, q, last):
    if last == 1:
        return first
    else:
        return q * rec_geometry_progression(first, q, last - 1)


def sum_progression(first, q, last):
    if last == 1:
        return first
    else:
        return rec_geometry_progression(first, q, last) + sum_progression(
            first, q, last - 1
        )


a_1 = int(input("Введите 1-ый член геометрической прогресии"))
q = int(input("Введите знаменатель прогрессии"))
n = int(input("Введите до какого члена мы находим прогрессию"))

f_num = rec_geometry_progression(a_1, q, n)
print("N-ый член прогрессии:", f_num)

sum_num = sum_progression(a_1, q, n)
print("Сумма 1-ых членов:", sum_num)
