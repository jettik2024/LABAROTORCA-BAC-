numbers = [12, 75, 43, 88, 5, 64, 50, 91, 28, 100]

even_numbers = []
greater_than_50 = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    if num > 50:
        greater_than_50.append(num)

print(f"Исходный список: {numbers}")
print(f"Чётные числа: {even_numbers}")
print(f"Числа больше 50: {greater_than_50}")
