# JSON (JavaScript Object Notation) — это текстовый формат для хранения и обмена данными.

# Он выглядит как словарь в Python, но есть отличия:
# В JSON ключи и строки всегда в двойных кавычках "
# Нет кортежей — только списки []

# Типы данных: строка, число, bool (true/false), null, список, объект.


# {
#     "name": "Hoji",
#     "age": 21,
#     "is_admin": true,
#     "skills": ["Python", "Django", "JavaScript"],
#     "details": {
#         "country": "Kyrgyzstan",
#         "city": "Osh"
#     }
#     "additional_info": null
# }


# В Python для работы с JSON есть встроенный модуль json.

from json import load, dumps
import json

# Python → JSON (сериализация)


# data = {
#     'name': "хожи",
#     "age": 21,
#     "is_admin": True,
#     "skills": ["Python", "Django", "JavaScript"]
# }


# json_str = dumps(data, ensure_ascii=False, indent=4)
# print(json_str, type(json_str))

# dumps = dump to string
# ensure_ascii=False → чтобы сохранить кириллицу
# indent=4 → красивый отступ



# JSON → Python (десериализация)

# json_str = '{"name": "Hoji", "age": 21, "is_admin": true}'

# python_dict = json.loads(json_str)

# print(python_dict, type(python_dict))

# loads = load from string
# Теперь это обычный словарь Python.



# Работа с JSON-файлами




# data = {
#     "students": [
#         {
#             "name": 'Ulugbek',
#             "age": '16',
#             "group": 'b15',
#         },
#         {
#             "name": 'Ulugbek',
#             "age": '16',
#             "group": 'b15',
#         },
#         {
#             "name": 'Ulugbek',
#             "age": '16',
#             "group": 'b15',
#         },
#     ]
# }


# # Запись в файл:
# file = open("/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/b15/json/main.json", "w")

# data = {
    # "name": "Hoji",
    # "age": 22,
    # "is_admin": True,
    # "skills": ["Python", "Django", "JavaScript"]
# }

# json.dump(data, file, ensure_ascii=False, indent=4)
# content = file.write(dist_to_json)

# Надо не забыть закрыть файл (close()), иначе может быть утечка памяти.
# Если произойдёт ошибка до close(), файл не закроется.










# Чтение из файла:
# file = open("/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/b15/json/main.json")

# # content = file.read()
# python_dict = json.load(file)
# print(python_dict)


# file.close()


# # Чтение из файла:
# with open("/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/b15/json/res.json", "r") as file:
#     content = json.load(file)


# print(content)



# Запись в файл:
# with open("main.json", "w") as file:
#     json.dump(data, file, ensure_ascii=False, indent=4)



# dump и load работают с файлами,
# dumps и loads — со строками.
