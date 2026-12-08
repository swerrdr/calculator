class Calculator:
    pass

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите число.")

def main():
    calc = Calculator()
    
    print("\n--- МЕНЮ КАЛЬКУЛЯТОРА (feature/menu) ---")
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Выход")

if __name__ == "__main__":
    main()