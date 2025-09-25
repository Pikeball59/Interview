from bracket_checker import check_skobki_balance

def contains_only_brackets(input_string):
    """Проверяем, что строка содержит только скобки ()[]{}"""
    allowed_chars = '()[]{}'
    for char in input_string:
        if char not in allowed_chars:
            return False
    return True

def main():
    # Тестовый пример из задания
    test_cases = [
        "(((([{}]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "}{}",
        "{{[(])]}}",
        "[[{())}]"
    ]

    print("Проверка сбалансированности скобок:")
    print("=" * 50)

    for test in test_cases:
        result = check_skobki_balance(test)
        print(f"{test} -> {result}")

    print("\n" + "=" * 50)

    # Ввод с консоли с проверкой на символы
    try:
        while True:
            user_input = input("\nВведите строку со скобками (или 'exit' для выхода): ").strip()

            if user_input.lower() == 'exit':
                print("Выход из программы.")
                break

            # Проверка на пустую строку
            if not user_input:
                print("Ошибка: Введена пустая строка. Введите скобки.")
                continue

            # Проверка, что введены только скобки
            if not contains_only_brackets(user_input):
                print("Ошибка: Строка должна содержать только скобки: ()[]{}")
                print("Пожалуйста, введите строку заново.")
                continue

            # После проверок, проверяю баланс
            result = check_skobki_balance(user_input)
            print(f"Результат: {result}")

    except KeyboardInterrupt:
        print("\n\nПрограмма завершена по запросу пользователя.")
    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")

if __name__ == "__main__":
    main()