n = int(input())

for i in range(1, n + 1):
    # Выводим пробелы для центрирования пирамиды
    for s in range(n - i):
        print(" ", end="")
        
    # Выводим возрастающую часть (от 1 до i)
    for j in range(1, i + 1):
        print(j, end="")
        
    # Выводим убывающую часть (от i - 1 до 1)
    for j in range(i - 1, 0, -1):
        print(j, end="")
        
    # Переходим на новую строку
    print()
