text = input("Введите произвольный текст: ")
start, end = map(int, input("Введите начальную и конечную позиции через пробел: ").split())
print(text[start - 1:end])