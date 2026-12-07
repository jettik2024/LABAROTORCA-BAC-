count = int(input("Сколько чисел вы хотите ввести? "))
numbers = []

for i in range(1, count + 1):
    num = float(input(f"Введите число {i}: "))
    numbers.append(num)

max_num = max(numbers)
min_num = min(numbers)
avg_num = sum(numbers) / count

above_avg = 0
for num in numbers:
    if num > avg_num:
        above_avg += 1

print("\nРезультаты:")
print(f"Максимальное: {max_num:g}")
print(f"Минимальное: {min_num:g}")
print(f"Среднее: {avg_num}")
print(f"Чисел больше среднего: {above_avg}")
