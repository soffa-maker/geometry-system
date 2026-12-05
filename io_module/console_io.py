from figures import Circle, Square, Triangle

def input_figure():
    print("\nВыберите фигуру:")
    print("1. Круг")
    print("2. Квадрат")
    print("3. Треугольник")
    
    choice = input("Ваш выбор (1-3): ")
    
    try:
        if choice == '1':
            r = float(input("Введите радиус: "))
            return Circle(r)
        elif choice == '2':
            s = float(input("Введите длину стороны: "))
            return Square(s)
        elif choice == '3':
            a = float(input("Введите сторону A: "))
            b = float(input("Введите сторону B: "))
            c = float(input("Введите сторону C: "))
            return Triangle(a, b, c)
        else:
            print("Неверный выбор.")
            return None
    except ValueError as e:
        print(f"Ошибка ввода: {e}")
        return None

def print_result(figure):
    if figure:
        print(f"--- Результаты ---")
        print(f"Тип фигуры: {figure.__class__.__name__}")
        print(f"Площадь: {figure.area():.2f}")
        print(f"Периметр: {figure.perimeter():.2f}")
        print(f"------------------")