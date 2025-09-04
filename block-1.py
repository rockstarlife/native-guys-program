import pysrt
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet, stopwords
import string
import re

# Инициализация лемматизатора и стоп-слов
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))  # Стоп-слова для английского
stop_words.update(['yeah', 'yep', 'nah'])  # Добавляем разговорные слова

# Функция для преобразования тега NLTK в тег WordNet
def get_wordnet_pos(word, tag):
    if tag.startswith('J'):  # Прилагательное
        return wordnet.ADJ
    elif tag.startswith('V'):  # Глагол
        return wordnet.VERB
    elif tag.startswith('N'):  # Существительное
        return wordnet.NOUN
    elif tag.startswith('R'):  # Наречие
        return wordnet.ADV
    return None

# Чтение субтитров
subs = pysrt.open('/home/neo/native-guys-program/subs-test.srt')
text = ' '.join(sub.text for sub in subs)  # Объединяем текст субтитров

# Токенизация и приведение к нижнему регистру
words = word_tokenize(text.lower())

# Фильтрация: убираем пунктуацию, числа, время, сокращения, стоп-слова
words = [word for word in words 
         if word not in string.punctuation 
         and not re.match(r'^\d+$|^\d+:\d+$|^\'[a-z]+$', word)  # Числа, время, сокращения вроде 'll
         and word != "n't"  # Явно исключаем n't
         and not re.match(r'^[a-z](\.|$)', word)  # Одиночные буквы и буквы с точкой (x, x.)
         and word not in stop_words  # Стоп-слова
         and len(word) > 1]  # Минимальная длина слова

# POS-тэггинг для точной лемматизации
tagged_words = nltk.pos_tag(words)

# Лемматизация
lemmas = set()  # Множество для исключения дубликатов
for word, tag in tagged_words:
    pos = get_wordnet_pos(word, tag)
    if pos:  # Если POS определён, лемматизируем с учётом части речи
        lemma = lemmatizer.lemmatize(word, pos=pos)
    else:
        lemma = lemmatizer.lemmatize(word)  # Без POS для простоты
    lemmas.add(lemma)

# Сортировка для читаемости
lemmas = sorted(lemmas)

# Запись в файл
with open('/home/neo/native-guys-program/initial-form.txt', 'w') as f:
    for lemma in lemmas:
        f.write(lemma + '\n')

print(f"Лемматизированные слова сохранены в initial-form.txt, всего: {len(lemmas)} слов")
