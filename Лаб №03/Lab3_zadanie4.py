"""Задание 3, страница 52
y(x) =
{
   x² - 3x + 2.5x²,      если x > 12.5
   eˣ + 5 + cos(0.001x), если 0 ≤ x ≤ 1
   x²,                   если x < 12.5
}
Промежуток исследования: [-5; 10] """

import math

x = -5
while x <= 10:
    if x > 12.5:
        y = pow(x, 2) - 3*x + (2.5*pow(x, 2))
        print("{:6.1f} | {:8.3f}".format(x, y))
    elif x >= 0 and x <= 1:
        y = math.exp(x) + 5 + math.cos(0.001 * x)
        print("{:6.1f} | {:8.3f}".format(x, y))
    else:
        y = pow(x, 2)
        print("{:6.1f} | {:8.3f}".format(x, y))

    x += 0.2

