import tkinter as tk
from tkinter import messagebox
from figures import Circle, Square, Triangle
from storage.json_storage import save_figures, load_figures

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Геометрические фигуры")
        self.figures = []

        # Выбор фигуры
        tk.Label(root, text="Выберите фигуру:").grid(row=0, column=0, pady=5)
        self.shape_var = tk.StringVar(value="Круг")
        shape_menu = tk.OptionMenu(root, self.shape_var, "Круг", "Квадрат", "Треугольник", command=self.update_fields)
        shape_menu.grid(row=0, column=1, pady=5)

        # Фрейм для полей ввода
        self.input_frame = tk.Frame(root)
        self.input_frame.grid(row=1, column=0, columnspan=2, pady=10)
        self.entries = {}
        
        # Кнопки
        btn_frame = tk.Frame(root)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        tk.Button(btn_frame, text="Рассчитать", command=self.calculate).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Сохранить в файл", command=self.save_data).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Загрузить из файла", command=self.load_data).pack(side=tk.LEFT, padx=5)

        # Вывод результата
        self.result_text = tk.Text(root, height=10, width=40)
        self.result_text.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

        self.update_fields()

    def update_fields(self, *args):
        for widget in self.input_frame.winfo_children():
            widget.destroy()
        self.entries = {}
        shape = self.shape_var.get()
        
        if shape == "Круг":
            tk.Label(self.input_frame, text="Радиус:").pack()
            self.entries["radius"] = tk.Entry(self.input_frame)
            self.entries["radius"].pack()
        elif shape == "Квадрат":
            tk.Label(self.input_frame, text="Сторона:").pack()
            self.entries["side"] = tk.Entry(self.input_frame)
            self.entries["side"].pack()
        elif shape == "Треугольник":
            tk.Label(self.input_frame, text="Сторона A:").pack()
            self.entries["a"] = tk.Entry(self.input_frame)
            self.entries["a"].pack()
            tk.Label(self.input_frame, text="Сторона B:").pack()
            self.entries["b"] = tk.Entry(self.input_frame)
            self.entries["b"].pack()
            tk.Label(self.input_frame, text="Сторона C:").pack()
            self.entries["c"] = tk.Entry(self.input_frame)
            self.entries["c"].pack()

    def calculate(self):
        try:
            shape = self.shape_var.get()
            if shape == "Круг":
                fig = Circle(float(self.entries["radius"].get()))
            elif shape == "Квадрат":
                fig = Square(float(self.entries["side"].get()))
            elif shape == "Треугольник":
                fig = Triangle(float(self.entries["a"].get()), 
                               float(self.entries["b"].get()), 
                               float(self.entries["c"].get()))
            
            self.figures.append(fig)
            res = f"Успешно создано: {shape}\nПлощадь: {fig.area():.2f}\nПериметр: {fig.perimeter():.2f}\n"
            self.result_text.insert(tk.END, res)
        except ValueError as e:
            messagebox.showerror("Ошибка данных", str(e))
        except Exception:
            messagebox.showerror("Ошибка", "Проверьте введенные данные.")

    def save_data(self):
        if not self.figures:
            messagebox.showinfo("Инфо", "Список фигур пуст.")
            return
        save_figures(self.figures, "figures_data.json")
        messagebox.showinfo("Успех", "Данные сохранены в figures_data.json")

    def load_data(self):
        try:
            loaded = load_figures("figures_data.json")
            self.figures.extend(loaded)
            self.result_text.insert(tk.END, f"Загружено фигур: {len(loaded)}\n")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить: {e}")

def run():
    root = tk.Tk()
    app = App(root)
    root.mainloop()