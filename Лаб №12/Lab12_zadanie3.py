import math
from abc import ABC, abstractmethod

class Figure(ABC):
    @abstractmethod
    def volume(self):
        pass

    @abstractmethod
    def surface_area(self):
        pass

    def __add__(self, other):
        return self._add_same(other)
    
    def _add_same(self, other):
        pass


class Parallelepiped(Figure):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def volume(self):
        return self.a * self.b * self.c

    def surface_area(self):
        return 2*(self.a * self.b + self.a * self.c + self.b * self.c)
    
    def _add_same(self, other):
        return Parallelepiped(self.a + other.a, self.b + other.b, self.c + other.c)
    
    def __str__(self):
        return f"Параллелепипед: {self.a}, {self.b}, {self.c}"
    

class TrianglePrism(Figure):
    def __init__(self, a, h):
        self.a = a      
        self.h = h      

    def _base_area(self):
        return (math.sqrt(3) / 4) * self.a ** 2

    def _base_perimeter(self):
        return 3 * self.a

    def volume(self):
        return self._base_area() * self.h

    def surface_area(self):
        return 2 * self._base_area() + self._base_perimeter() * self.h

    def _add_same(self, other):
        return TrianglePrism(self.a + other.a, self.h + other.h)

    def __str__(self):
        return f"Треугольная призма: {self.a}, {self.h})"
    

print("Создаём фигуры:")
p1 = Parallelepiped(2, 3, 4)
p2 = Parallelepiped(1, 2, 3)
t1 = TrianglePrism(5, 10)
t2 = TrianglePrism(2, 3)

print(p1)
print(p2)
print(t1)
print(t2)

print("Объёмы и площади:")
print(f"{p1}: V = {p1.volume():.2f}, S = {p1.surface_area():.2f}")
print(f"{p2}: V = {p2.volume():.2f}, S = {p2.surface_area():.2f}")
print(f"{t1}: V = {t1.volume():.2f}, S = {t1.surface_area():.2f}")
print(f"{t2}: V = {t2.volume():.2f}, S = {t2.surface_area():.2f}")

print("Складываем фигуры одного типа:")
p3 = p1 + p2   
t3 = t1 + t2   

print(f"{p1} + {p2} = {p3}")
print(f"Объём суммы: {p3.volume():.2f}, площадь поверхности: {p3.surface_area():.2f}")
print(f"{t1} + {t2} = {t3}")
print(f"Объём суммы: {t3.volume():.2f}, площадь поверхности: {t3.surface_area():.2f}")
