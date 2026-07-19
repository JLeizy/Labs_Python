import math

def length_otr(x1,y1,x2,y2):
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)

x1 = float(input("Введите координаты 1-ой вершины по Ox"))
y1 = float(input("Введите координаты 1-ой вершины по Oy"))
x2 = float(input("Введите координаты 2-ой вершины по Ox"))
y2 = float(input("Введите координаты 2-ой вершины по Oy"))
x3 = float(input("Введите координаты 3-ой вершины по Ox"))
y3 = float(input("Введите координаты 3-ой вершины по Oy"))

point_1 = (x1,y1)
print("AB:", point_1)
point_2 = (x2,y2)
print("BC:", point_2)
point_3 = (x3, y3)
print("AC:", point_3)

AB = length_otr(x1, y1, x2, y2)
BC = length_otr(x2, y2, x3, y3)
AC = length_otr(x1, y1, x3, y3)

P = AB + BC + AC
print("Перимерт =", P)