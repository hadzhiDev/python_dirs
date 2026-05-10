# Что такое строка

# Строка (string) — это последовательность символов, заключённая в кавычки.

name = 'Hoji'
last_name = "Muhammad" 
text = """ 
ejdgcjed
edc
edc
ed
"""
text2 = '''
wscwscwds
c
w
dcw
d

'''

# print(name, last_name)
# print(text2)
input()


# Индексация (индексы)

# Каждый символ в строке имеет свой номер — индекс.
# Индексация начинается с 0:

language = "Python N1"

# print(language[-6]) # h
# print(language[0]) # P
# print(language[1]) # y
# print(language[8]) # 1


# Функция len()

# Функция len() возвращает длину строки (количество символов).

# print(len(language)) # int


# "23423wedcedce?<>


# Конкатенация и умножение строк

# Можно соединять строки с помощью +
# и повторять строку с помощью *.

s1 = "Java"
s2 = "Script"

# print(s1 + s2) # JavaScript
# print(s1 * 2) # JavaJava
# print(s2 * 4) # ScriptScriptScriptScript

# num = "10"
# print(num * 5) # 1010101010





# Проверка наличия подстроки

# Операторы in и not in проверяют, содержится ли подстрока в строке.

text1 =  "Python is better then JavaScript"

# print("Java" not in text1) # False
# print("Java" not in text1) # True



# Форматирование строк (f-string)

# Позволяет вставлять переменные прямо в текст.

# text = f"""
# {text1},
# {text1},
# """


# print(text)




# Перебор строки в цикле

lang = "Python"

# for wdwds in lang:
#     print(wdwds)

len_of_s = len(lang)

# print(len_of_s) # 6

# for i in range(len_of_s):
#     # print(i)
#     print(lang[i], i)

i = 0

# while i < len(lang):
#     print(lang[i])
#     i = i + 1


# гласные = "аеёиоуыэюя" 
# text = "Перебор строки в цикле"

# kolichestvo_glasnyx = 0

# for bukva in text:
#     if bukva in гласные:
#         kolichestvo_glasnyx += 1

# print(kolichestvo_glasnyx)





# Что такое строка

# Строка (string) — это последовательность символов, заключённая в кавычки.


# Индексация (индексы)

# Каждый символ в строке имеет свой номер — индекс.
# Индексация начинается с 0:

# Функция len()

# Функция len() возвращает длину строки (количество символов).


# Конкатенация и умножение строк

# Можно соединять строки с помощью +
# и повторять строку с помощью *.


# Проверка наличия подстроки

# Операторы in и not in проверяют, содержится ли подстрока в строке.