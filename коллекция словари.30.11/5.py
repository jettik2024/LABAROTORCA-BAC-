import string

word_stats = {}

while True:
    line = input()
    if line == "":
        break
        
    # Убираем знаки препинания и переводим в нижний регистр
    clean_line = ""
    for char in line.lower():
        if char not in string.punctuation:
            clean_line += char
            
    # Разбиваем строку на слова и считаем их
    for word in clean_line.split():
        word_stats[word] = word_stats.get(word, 0) + 1

print(f"Статистика слов: {word_stats}")
