import math

x = int(input ('Введите x '))
print('x = ', x)

y = int(input ('Введите y '))
print('y = ', y)

z = int(input ('Введите z '))
print('z = ', z)

a = (1 + y) * ((x + y) / (math.pow(x, 2) + 4)) / ((math.exp(-x - 2) + 1) / (math.pow(z, 2) + 4))
b = (1 + math.cos(y - 2)) / ( math.pow(x, 4/2) + math.pow(math.sin(z), 2))

print('Ваше итоговое значение a = ', a)
print('Ваше итоговое значение b = ', b)
