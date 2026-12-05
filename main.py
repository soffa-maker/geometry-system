from figures import Circle, Square, Triangle

def run():
    print("=== Система Геометрических фигур ===")
    c = Circle(5)
    print(f"Круг (R=5): Площадь = {c.area():.2f}, Периметр = {c.perimeter():.2f}")

if __name__ == "__main__":
    run()