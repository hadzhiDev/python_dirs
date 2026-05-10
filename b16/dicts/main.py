# Словарь (dict) — это неупорядоченная коллекция пар


student = {
    "name": "Busora",
    "age": 15,
    "group": "b16",
}

students = [
    student,
    {
        "name": "Nurullo",
        "age": 15,
        "group": "b16",
    }, 
    {
        "name": "Muhammadamin",
        "age": 15,
        "group": "b16",
    }
]

# print(students[0])

# print(student["name"])

# Ключевые особенности:
# Каждый элемент состоит из ключа (key) и значения (value).
# Ключи всегда уникальны.
# Можно обращаться к значениям по ключу:
# print(user["name"])  # Busora
# Можно изменять, добавлять и удалять элементы.


# student["name"] = "Busora2"
# student["language"] = "Python"


# print(student["name"])
# print(student["language"])
# print(student)

# Создание словаря

# d = {2, 34, }
# print(d, type(d))


# Обращение к элементам

# print(student["city"])

# Если ключа нет — будет ошибка.
# Чтобы избежать ошибки, можно использовать метод .get():




# Изменение и добавление элементов




# Перебор словаря


student = {
    "name": "Busora",
    "age": 15,
    "group": "b16",
    # "email": "busa@gmail.com",
    "address": {
        "street": "Kiyeva 64",
        "city": "Osh",
        "country": "Kyrgyzstan"
    },
    "friends": [
        {

        },
        {

        }
    ]
}

# print(student.get("email", "Email Not Found"))

# for key in student:
#     print(key, ": ", student[key])




group = {
    "name": "b15",
    "diraction": "Back-End",
    "room_number": 3,
    "mentor": "Hojiakbar",
    # "students": [
    #     {
            
    #     }
    # ]
}

# removed_item = group.pop("email", "b2")

# print(removed_item)
# print(group)

group.update({"students_count": 7, "time": "16:00-18:00"})
print(group)

# group.clear() очищает словарь.
# group2 = group.copy()

# group["name"] = "f16"

# print(group2)


# print(group.items())

# for key, val in group.items():
#     print(key, ":", val)

# print(group.keys())

# for key in group.keys():
#     print(key)

# print(group.values())


