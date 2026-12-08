class Calculator:
    def add(self, a, b):
        """Возращает сумму двух чисел."""
        return a + b

    def subtract(self, a, b):
        """Возращает разность двух чисел."""
        return a - b

    def multiply(self, a, b): 
        """Возвращает произведение двух чисел."""
        return a * b

    def divide(self, a, b):
        """Возвращает результат деления двух чисел."""
        return a / b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите число.")

def main():
    calc = Calculator()
    
    while True:
        print("\n--- МЕНЮ КАЛЬКУЛЯТОРА (feature/menu) ---")
        print("1. Сложение (+)")
        print("2. Вычитание (-)")
        print("3. Умножение (*)")
        print("4. Деление (/)")
        print("5. Выход")
        
        choice = input("Выберите операцию (1-5): ")

        if choice == '5':
            print("До свидания!")
            break

        if choice in ['1', '2', '3', '4']:
            num1 = get_number("Введите первое число: ")
            num2 = get_number("Введите второе число: ")

            result = None
            if choice == '1':
                result = calc.add(num1, num2)
            elif choice == '2':
                result = calc.subtract(num1, num2)
            elif choice == '3':
                result = calc.multiply(num1, num2)
            elif choice == '4':
                result = calc.divide(num1, num2)

            if result is not None:
                print(f"Результат: {result}")
        else:
            print("Неверный выбор, попробуйте снова.")



if __name__ == "__main__":
    main()