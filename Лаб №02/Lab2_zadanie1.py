import math

x_0 = float(input("Введите x_0(Координата точки A)"))
y_0 = float(input("Введите y_0 (Координата точки A)"))
print("Точка A", (x_0, y_0))

x_1 = float(input("Введите x_1(Координата точки B)"))
y_1 = float(input("Введите y_1(Координата точки B)"))
print("Точка B", (x_1,y_1))

x = float(0.0)
y = float(0.0)
O = math.sqrt(math.pow(x, 2) + math.pow(y, 2))
print("Точка O", O)

A = math.sqrt(math.pow(x_0, 2) + math.pow(y_0,  2))
B = math.sqrt(math.pow(x_1, 2) + math.pow(y_1, 2))

rastA_O = A - O
rastB_O = B - O

if rastA_O > rastB_O:
    print("Точка A наиболее удалена от начала координат")
elif rastA_O < rastB_O:
    print("Точка B наиболее удалена от начала координат")
else:
    print("Точки одинаковы")
