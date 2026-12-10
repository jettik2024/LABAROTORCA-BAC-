count = int(input("Сколько чисел вы хотите ввести? "))
numbers = []

for i in range(1, count + 1):
    num = float(input(f"Введите число {i}: "))
    numbers.append(num)

max_val = max(numbers)
min_val = min(numbers)
average = sum(numbers) / count

# Считаем числа, которые строго больше среднего
above_avg = 0
for num in numbers:
    if num > average:
        above_avg += 1

print("\nРезультаты:")
print(f"Максимальное: {max_val:g}")
print(f"Минимальное: {min_val:g}")
print(f"Среднее: {average}")
print(f"Чисел больше среднего: {above_avg}")
