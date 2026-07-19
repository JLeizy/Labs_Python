#Даны два числа n и m.
#Создайте двумерный массив размером n×m и заполните его символами "." и "*" в шахматном порядке.
#В левом верхнем углу должна стоять точка.

n = int(input("Введите количество строк:"))
print("Строк:", n)
m = int(input("Введите количество столбцов:"))
print("Столбцов:", m)

matrix = []
for i in range(n):
    matrix_1 = []
    for j in range(m):
        if ((i % 2 == 0 and j % 2 == 0) or (i % 2 == 1 and j % 2 == 1)):
            matrix_1.append(".")
        else:
            matrix_1.append("*")
    matrix.append(matrix_1)

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(matrix[i][j], end= ' ')
    print()

