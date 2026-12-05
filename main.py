import sys
from gui.app import run as run_gui
from io_module.console_io import input_figure, print_result

def main():
    print("Запуск системы...")
    print("Выберите режим работы:")
    print("1. Графический интерфейс (GUI)")
    print("2. Консольный режим")
    
    choice = input("Ваш выбор (1-2): ")
    
    if choice == '1':
        print("Запуск GUI...")
        run_gui()
    elif choice == '2':
        print("Запуск консольного режима...")
        fig = input_figure()
        if fig:
            print_result(fig)
    else:
        print("Неверный выбор. Выход.")
        sys.exit(1)

if __name__ == "__main__":
    main()