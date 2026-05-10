# JSON (JavaScript Object Notation) — это текстовый формат для хранения и обмена данными.

# Он выглядит как словарь в Python, но есть отличия:
# В JSON ключи и строки всегда в двойных кавычках "
# Нет кортежей — только списки []

# Типы данных: строка, число, bool (true/false), null, список, объект.


my_info = {
    'name': "Hojiakbar",
    'age': 22,
    'is_student': False,
    'skills': ['Python', 'JavaScript', 'SQL'],
    'level': "Middle",
    'height': 177.5,
    'weight': 63,
    'additional_info': None,
    'nationality': 'uzbek'
}

my_info = '''{
    "name": "Hojiakbar",
    "age": 22,
    "is_student": false,
    "skills": ["Python", "JavaScript", "SQL"],
    "level": "Middle",
    "height": 177.5,
    "weight": 63,
    "additional_info": null,
    "nationality": "uzbek",
}'''


import json
# Python → JSON (сериализация)


my_info = {
    'name': "Хожи",
    'age': 22,
    'is_student': False,
    'skills': ['Python', 'JavaScript', 'SQL'],
    'level': "Middle",
    'height': 177.5,
    'weight': 63,
    'additional_info': None,
    'nationality': 'uzbek',
}

# print(type(my_info))
# my_info = json.dumps(my_info, ensure_ascii=False, indent=4)
# print( type(my_info))
# print(my_info)

# dumps = dump to string
# ensure_ascii=False → чтобы сохранить кириллицу
# indent=4 → красивый отступ



# JSON → Python (десериализация)

# json_data = '{"name": "hoji", "age": 22}'
# print(type(json_data))

# data = json.loads(json_data)

# # print(type(data))
# print(data)






questions = [
    {
        "title": "Сколько континентов в мире?",
        "variants": [
            {"answer": 4, "is_true": False},
            {"answer": 5, "is_true": False},
            {"answer": 7, "is_true": True},
            {"answer": 6, "is_true": False},
        ]
    },
]

questions = ''