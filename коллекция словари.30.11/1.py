fruits = {
    "яблок": 5,
    "банана": 3,
    "апельсинов": 10,
    "арбуза": 33
}

# Начальный вывод
for fruit, count in fruits.items():
    print(f"За прилавком есть {count} {fruit}")

# Продали 2 яблока
fruits["яблок"] -= 2

# Ашот Похититель Арбузов украл все арбузы
fruits["арбуза"] = 0

print("-" * 30)

# Итоговый вывод
for fruit, count in fruits.items():
    print(f"За прилавком осталось {count} {fruit}")
