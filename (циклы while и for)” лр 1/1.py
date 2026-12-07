number = int(input("Введите положительное целое число: "))
total = 0

while number > 0:
    digit = number % 10
    total += digit
    number //= 10

print(total)
