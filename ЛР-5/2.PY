a, b, c = map(int, input("Введите 3 целых числа через пробел: ").split())

prod1 = a * b
prod2 = b * c
prod3 = c * a

res1 = a ** 4
res2 = b % c
res3 = c // prod1

print(f"{a} * {b} = {prod1}")
print(f"{b} * {c} = {prod2}")
print(f"{c} * {a} = {prod3}")

print(f"{a} ** 4 = {res1}")
print(f"{b} % {c} = {res2}")
print(f"{c} // {prod1} = {res3}")

total_sum = res1 + res2 + res3
print(f"Сумма результатов ({res1} + {res2} + {res3}) = {total_sum}")