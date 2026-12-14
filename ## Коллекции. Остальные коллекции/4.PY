# 1. Ввод текста
text = input("Введите текст: ")

# 2. Преобразование в множество уникальных слов в нижнем регистре
words = set(text.lower().split())

# Количество уникальных слов
print(f"\nУникальные слова: {len(words)}")

# Слова длиной более 5 символов
long_words = {word for word in words if len(word) > 5}
print(f"Длинные слова: {long_words}")

# Проверка наличия ключевых слов
has_keywords = "python" in words or "programming" in words
print(f"Найдены ключевые слова: {has_keywords}")
