import math
from .base import Figure

class Circle(Figure):
    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")
        self.radius = radius
    def area(self): return math.pi * self.radius ** 2
    def perimeter(self): return 2 * math.pi * self.radius
    def to_dict(self): return {"type": "circle", "radius": self.radius}

class Square(Figure):
    def __init__(self, side: float):
        if side <= 0:
            raise ValueError("Сторона должна быть положительной")
        self.side = side
    def area(self): return self.side ** 2
    def perimeter(self): return 4 * self.side
    def to_dict(self): return {"type": "square", "side": self.side}

class Triangle(Figure):
    def __init__(self, a: float, b: float, c: float):
        if min(a, b, c) <= 0:
            raise ValueError("Стороны должны быть положительными")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Нарушено неравенство треугольника")
        self.a, self.b, self.c = a, b, c
    def area(self):
        p = self.perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))
    def perimeter(self): return self.a + self.b + self.c
    def to_dict(self): return {"type": "triangle", "a": self.a, "b": self.b, "c": self.c}