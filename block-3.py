# Чтение списка лемматизированных слов из субтитров
with open('/home/neo/native-guys-program/initial-form.txt', 'r') as f:
    initial_words = {line.strip() for line in f if line.strip()}

# Чтение списка известных слов
with open('/home/neo/native-guys-program/known-words.txt', 'r') as f:
    known_words = {line.strip() for line in f if line.strip()}

# Неизвестные слова: те, что в initial, но не в known
unknown_words = initial_words - known_words

# Сортировка для читаемости
unknown_words = sorted(unknown_words)

# Запись в файл
with open('/home/neo/native-guys-program/unknown-words.txt', 'w') as f:
    for word in unknown_words:
        f.write(word + '\n')

print(f"Неизвестные слова сохранены в unknown-words.txt, всего: {len(unknown_words)} слов")
