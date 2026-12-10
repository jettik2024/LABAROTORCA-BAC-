n = int(input())

for i in range(1, n + 1):
    # Вывод пробелов слева для выравнивания
    for _ in range(n - i):
        print(" ", end="")
    
    # Вывод чисел по возрастанию (от 1 до i)
    for j in range(1, i + 1):
        print(j, end="")
        
    # Вывод чисел по убыванию (от i - 1 до 1)
    for j in range(i - 1, 0, -1):
        print(j, end="")
        
    # Переход на новую строку
    print()
