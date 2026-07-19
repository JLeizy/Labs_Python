""" Задание 3, страница 51
y = 1.8x² - sin10x. Интервал -> [0.2;2.2]  """

import math

print("   x  |    y ")
x = 0.2

while x <= 2.2:
    y = 1.8 * pow(x, 2) - math.sin(10 * x)
    print(" {:4.1f} | {:8.3f}".format(x, y))
    x = x + 0.2