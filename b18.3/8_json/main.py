# JSON (JavaScript Object Notation) — это текстовый формат для хранения и обмена данными.

# Он выглядит как словарь в Python, но есть отличия:
# В JSON ключи и строки всегда в двойных кавычках "
# Нет кортежей — только списки []

# Типы данных: строка, число, bool (true/false), null, список, объект.

'Python'
[]
{'name': "hoji"}
2
2.5
True / False
None
()
{}


""
[]
{"name": "Hoji"}
true / flase
null
5
5.4
{}


import json


# # JSON → Python (десериализация)

json_data = '{"name": "Said", "age": 12, "stack": ["html", "css", "JS", "Python"], "is_stuent": true}'

# print(type(json_data))

# python_data = json.loads(json_data)

# print(type(python_data))



# Python → JSON (сериализация)

# python_data = {"name": "Said", "age": 12, "stack": ["html", "css", "JS", "Python",]}

# print(type(python_data))

# json_str = json.dumps(python_data)

# print(type(json_str))





# Добавление данных

# Задача:
#  1. Преобразовать JSON в словарь.
#  2. Добавить "city": "Osh".
#  3. Преобразовать обратно в JSON строку.

data = '{"username": "hadzhi17", "email": "hadzhi@gmail.com"}'
# print(len(data))

python_data = json.loads(data)

city = input("vvedite vash gorod: ")

python_data["city"] = city

json.dumps(python_data)


