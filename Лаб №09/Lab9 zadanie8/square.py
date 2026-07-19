""" square.py — модуль для вычисления площадей фигур """

from math import pi

def rectangle(a, b):
    """Площадь прямоугольника"""
    return a * b

def triangle(base, height):
    """Площадь треугольника"""
    return 0.5 * base * height

def circle(r):
    """Площадь круга"""
    return round(pi * r ** 2, 4)