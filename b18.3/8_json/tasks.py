# Работа со списком пользователей

# Дана JSON строка:

data = '''
[
    {"name": "Ali", "age": 14},
    {"name": "Dior", "age": 15},
    {"name": "Hoji", "age": 22},
    {"name": "Begijon", "age": 22}
]
'''

# Нужно:

# Преобразовать JSON в Python список.
# Вывести имена пользователей старше 18 лет.

import json

# print(type(data))

python_list = json.loads(data)

# print(type(python_list))

for user in python_list:
    if user["age"] > 18:
        print(user["name"], user["age"])


# Самый дорогой товар

# Дана JSON строка:

# data = '''
# [
#     {"name": "apple", "price": 180},
#     {"name": "banana", "price": 210},
#     {"name": "cheese", "price": 120},
#     {"name": "bread", "price": 35}
# ]
# '''

# Нужно:

# Преобразовать JSON в Python объект.
# Найти самый дорогой товар.
# Вывести его название и цену.




# Добавление данных

# Дана JSON строка:

data = '''
[
    {"product": "apple", "price": 1.2},
    {"product": "banana", "price": 0.8}
]
'''

# Нужно:

# Преобразовать JSON в Python объект.
# Добавить новый товар:
{"product": "milk", "price": 1.5}

# Преобразовать обратно в JSON строку.
# Вывести результат.