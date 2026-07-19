import geometry.planimetry as plan
import geometry.stereometry as ster

rect = plan.Rectangle(3, 4)
circle = plan.Circle(5)
cuboid = ster.Cuboid(2, 3, 4)
ball = ster.Ball(5)

print("Площадь прямоугольника 3×4:", rect.square())
print("Периметр прямоугольника 3×4:", rect.perimeter())
print("Площадь круга радиусом 5:", circle.square())
print("Длина окружности радиусом 5:", circle.length())
print("Площадь поверхности кубоида:", cuboid.S())
print("Объём кубоида:", cuboid.V())
print("Площадь поверхности шара радиусом 5:", ball.S())
print("Объём шара радиусом 5:", ball.V())