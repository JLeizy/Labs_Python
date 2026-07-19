import square

print("Выберите фигуру:")
print("1 — Прямоугольник")
print("2 — Треугольник")
print("3 — Круг")
choice = int(input("Ваш выбор: "))

if choice == 1:
    a = float(input("Введите ширину a: "))
    b = float(input("Введите высоту b: "))
    print("Площадь прямоугольника =", square.rectangle(a, b))
elif choice == 2:
    base = float(input("Введите основание: "))
    height = float(input("Введите высоту: "))
    print("Площадь треугольника =", square.triangle(base, height))
elif choice == 3:
    r = float(input("Введите радиус: "))
    print("Площадь круга =", square.circle(r))
else:
    print("Неверный выбор!")