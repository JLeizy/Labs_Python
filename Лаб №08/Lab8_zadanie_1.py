import math

def y():
    a = (15 + math.sqrt(8)) / (8 + math.sqrt(15))
    b = (6 + math.sqrt(12)) / (12 + math.sqrt(6))
    c = (7 + math.sqrt(21)) / (21 + math.sqrt(7))
    rezult = a + b + c
    return rezult

print("Значение y:", y())