import string
from collections import Counter

print("Введите текст (для завершения ввода нажмите Enter на пустой строке):")
lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

full_text = " ".join(lines).lower()

# Убираем знаки препинания
clean_text = ""
for char in full_text:
    if char not in string.punctuation:
        clean_text += char

words = clean_text.split()

if words:
    longest_word = max(words, key=len)
    shortest_word = min(words, key=len)
    avg_length = sum(len(w) for w in words) / len(words)
    top_5 = Counter(words).most_common(5)

    print(f"\nСамое длинное слово: {longest_word}")
    print(f"Самое короткое слово: {shortest_word}")
    print(f"Средняя длина: {avg_length:.1f}")
    print(f"Топ-5 слов: {top_5}")
else:
    print("Вы не ввели ни одного слова.")
