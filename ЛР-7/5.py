num1_str, operator, num2_str = input("Введите выражение (например, 5 + 3): ").split()
num1 = float(num1_str)
num2 = float(num2_str)

if operator == "+":
    print("Результат:", num1 + num2)
elif operator == "-":
    print("Результат:", num1 - num2)
elif operator == "*":
    print("Результат:", num1 * num2)
elif operator == "/":
    if num2 != 0:
        print("Результат:", num1 / num2)
    else:
        print("Ошибка: деление на ноль")
else:
    print("Неизвестный оператор")
