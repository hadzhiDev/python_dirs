# Задача 1. Проверка на палиндром 

# Пользователь вводит строку, нужно проверить, является ли она палиндромом (одинаково читается в обе стороны),
# при этом игнорировать пробелы и регистр.
# Пример: "Never odd or even" → палиндром


# "radar"
# "sport"
# "kiyik"
# "Never odd or even"

# text = input("vvedite stroku: ")

# converted = text.replace(" ", "").upper()

# reversed = converted[::-1]

# # print(converted)

# if converted == reversed:
#     print("палиндром")
# else:
#     print("ne палиндром")









# print("палиндром") if converted == reversed else print("ne палиндром")









# Задание 2 — Анализ текста

# Дана строка:
text = "Python is easy and Python is powerful"

# Нужно:

# Посчитать количество слов
# Посчитать сколько раз встречается слово "Python"
# Заменить "Python" на "Java"

# words_count = len(text.split(' '))

# print(words_count)

# python_count = text.count("Python")
# print(python_count)




# Задание 3 — Проверка пароля

# Пользователь вводит пароль.

# Программа должна проверить:

# длина минимум 8 символов
# содержит хотя бы одну цифру
# содержит хотя бы одну заглавную букву

# password = input("vvedite parol: ")
# is_valid = True

# if len(password) < 8:
#     print("Длина пароля должна быть не менее 8 символов.")
#     is_valid = False



# if is_valid:
#     print("Пароль надёжный")
# else:
#     print("Пароль не надёжный")



# Задание 1 — Скрытие данныe карты

# Дана строка:
# card = "1234-5678-9012-3456"


# Нужно скрыть все цифры кроме последних четырёх.

# Результат:
# ****-****-****-3456


card_number = "1234-5678-9012-3456-1232"

# secret_card = "****-****-****-" + card_number[-4:]
# print(secret_card)

secret_card = ""

for i in range(len(card_number)-4):
    if card_number[i].isdigit():
        secret_card += "*"
        continue
    secret_card += card_number[i]

print(secret_card+card_number[-4:])






        



# Задание 2 — Проверка анаграммы

# Напишите программу, которая проверяет, являются ли две строки анаграммами.

# Пример:
# listen
# silent


word1 = "listen"
word2 = "silently"

# if sorted(word1) == sorted(word2):

# anogramm = True

# for l in word1:
#     if l not in word2:
#         anogramm = False

# for l in word2:
#     if l not in word1:
#         anogramm = False

# print("anogram", anogramm)






# Задание 3 — Самое длинное слово

# Пользователь вводит предложение.

# Программа должна найти самое длинное слово.



# text = input("vvedite text: ")

# "python is the best"

# l = text.split(' ')

# print(l)

# longiest = ''

# for word in l:
#     if len(word) > len(longiest):
#         longiest = word

# print(longiest)








# Задание 4 — CamelCase → snake_case

# Дана строка:

# text = "HelloWorldPython"


# Результат должен быть:

# hello_world_python


# text = "HelloWorldPython" # "hello_world_python"

# snake_case_text = ""


# for l in text:
#     if l.isupper():
#         snake_case_text += "_" + l.lower()
#         continue

#     snake_case_text += l

# print(snake_case_text[1:])


"()" # True
")()" # False
"((()))" # True
""




# Задание 1 — Проверка никнейма

# Пользователь вводит никнейм.

# Нужно проверить:
# ник не содержит пробелов
# ник не короче 4 символов
# ник состоит только из букв и цифр

# Если всё правильно → вывести:
# Ник принят



# Задание 3 — Подсчёт гласных букв

# Пользователь вводит текст.

# Программа должна посчитать количество гласных букв:

# a e i o u y


# Задание 4 — Форматирование предложения

# Пользователь вводит предложение.

# Программа должна:

# ✔ убрать лишние пробелы
# ✔ сделать первую букву заглавной
# ✔ остальные буквы маленькими