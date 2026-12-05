import json
import os
from figures import Circle, Square, Triangle

def save_figures(figures, filename="data.json"):
    data = [fig.to_dict() for fig in figures]
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"Данные сохранены в {filename}")

def load_figures(filename="data.json"):
    if not os.path.exists(filename):
        print(f"Файл {filename} не найден.")
        return []
    
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    figures = []
    for item in data:
        try:
            if item["type"] == "circle":
                figures.append(Circle(item["radius"]))
            elif item["type"] == "square":
                figures.append(Square(item["side"]))
            elif item["type"] == "triangle":
                figures.append(Triangle(item["a"], item["b"], item["c"]))
        except Exception as e:
            print(f"Ошибка при загрузке фигуры: {e}")
            
    return figures