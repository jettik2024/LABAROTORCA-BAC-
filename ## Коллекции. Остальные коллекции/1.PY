from math import sqrt

# 1–2. Создание кортежей с координатами
point_a = (3, 7)
point_b = (10, 2)

# 3. Распаковка координат
x1, y1 = point_a
x2, y2 = point_b

# 4. Вычисление расстояния
distance = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

# 5. Вывод результата (с округлением до 2 знаков, как в примере)
print(f"Точка A: {point_a}")
print(f"Точка B: {point_b}")
print(f"Расстояние между точками: {distance:.2f}")
