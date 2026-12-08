class Calculator:
    pass

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите число.")

def main():
    print("Консольный калькулятор v0.1.0")

if __name__ == "__main__":
    main()