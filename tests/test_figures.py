import pytest
from figures import Circle, Square, Triangle

def test_circle():
    c = Circle(5)
    assert round(c.area(), 2) == 78.54
    assert round(c.perimeter(), 2) == 31.42

def test_square():
    s = Square(4)
    assert s.area() == 16
    assert s.perimeter() == 16

def test_triangle():
    t = Triangle(3, 4, 5)
    assert round(t.area(), 2) == 6.0
    assert t.perimeter() == 12

def test_invalid_radius():
    with pytest.raises(ValueError):
        Circle(-1)

def test_invalid_triangle():
    with pytest.raises(ValueError):
        Triangle(1, 2, 10)