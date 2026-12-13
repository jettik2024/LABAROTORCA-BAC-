word_stats = {}
punctuation = ".,!?:;-—\"'()[]{}"

print("Введите текст (для завершения нажмите Enter на пустой строке):")

while True:
    line = input()
    if line == "":
        break
        
    words = line.lower().split()
    for word in words:
        clean_word = word.strip(punctuation)
        if clean_word:
            word_stats[clean_word] = word_stats.get(clean_word, 0) + 1

print(f"Статистика слов: {word_stats}")
