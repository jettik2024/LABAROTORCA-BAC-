def create_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter

# Проверка
counter = create_counter()
print(counter())  # 1
print(counter())  # 2
print(counter())  # 3
