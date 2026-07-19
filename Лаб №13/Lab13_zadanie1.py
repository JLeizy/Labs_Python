class rectangle:
    def __init__(self, a, b):
        self._a = a
        self._b = b 
    
    def __str__(self):
        return f"Длины сторон прямоугольника {self._a} и {self._b}"
    
    def perimetr(self):
        return (self._a + self._b) * 2
    
    def ploshad(self):
        return self._a * self._b
    
    def proverka(self):
        if self._a == self._b:
            return f"Прямоугольник является квадратом"
        else:
            return f"Не является"
    
    @property
    def a(self):
        return self._a
    
    @a.setter
    def a(self, value):
        if value <= 0:
            return f"Некорректность"
        else:
            self._a = value
    
    @property
    def b(self):
        return self._b
    
    @b.setter
    def b(self, value):
        if value <= 0:
            return f"Некорректность"
        else:
            self._b = value

    def __getitem__(self, index):
        if index == 0:
            return self._a
        elif index == 1:
            return self._b
        else:
            return f"Некорректность"
    
    def __add__(self, value):
        return rectangle(self._a + value, self._b + value)
        
    def __sub__(self, value):
        return rectangle(self._a - value, self._b - value)
    
    def __mul__(self, value):
        return rectangle(self._a * value, self._b * value)
    
    def __bool__(self):
        return self._a == self._b
    
    def print_sides(self):
        print(f"Длины сторон прямоугольника: {self._a} и {self._b}")
    
rect = rectangle(5, 7)
rect.print_sides()
print("Периметр", rect.perimetr())
print("Площадь", rect.ploshad())
print("Квадрат ли", rect.proverka())

rect.a = 10
rect.b = 10
rect.print_sides()

print("Сторона a", rect[0])
print("Сторона b", rect[1])

rect2 = rect + 2
print("После +2 ", rect2)
rect3 = rect - 3
print("Псоле -3 ", rect3)
rect4 = rect * 2
print("После * 2", rect4)

if rect:
    print("Прямоугольник является квадратом")
else:
    print("Не является")