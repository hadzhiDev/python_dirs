# Подсчёт частоты слов
# text = "apple banana apple orange banana apple"

# Создай словарь, где:
# ключ → слово
# значение → сколько раз встречается
# Используй .get()

text = "apple banana apple orange banana apple"

words_list = text.split(' ')
print(words_list)

words_dict = {}

for word in words_list:
    if words_dict.get(word):
        words_dict[word] += 1
    else:
        words_dict[word] = 1
print(words_dict)


# Удаление по условию
# inventory = {
#     "pen": 10,
#     "pencil": 0,
#     "book": 5,
#     "eraser": 0
# }

# Удали все товары с количеством 0
# Подсказка: 