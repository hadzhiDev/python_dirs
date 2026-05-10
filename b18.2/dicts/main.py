# Словарь (dict) — это неупорядоченная коллекция пар

# key- value

# Ключевые особенности:
# Каждый элемент состоит из ключа (key) и значения (value).
# Ключи всегда уникальны.
# Можно обращаться к значениям по ключу:
# print(mentor["name"])  # Hojiakbar
# Можно изменять, добавлять и удалять элементы.

mentor = {
    "name": "Hoji",
    "age": 22,
    "postition": "Back-End Dev",
    "stack": [
        'HTML',
        "CSS",
        "JS",
        "Python",
        "Django"
    ],
    "balance": 50.6 # $
}

# mentor = dict(name='Hoji', age=22)

# print(mentor)


# dict1 = {a: a ** 2 for a in range(7)}

# print(dict1)

# print(mentor.get("car", "Does not have a car"))

# print(mentor["name"])
# print(mentor["age"])
# print(mentor["postition"])

# print(mentor["stack"])

# mentor["stack"].append("FastAPI")

# print(mentor["stack"])

# {}.get()



# d = {}
# d2 = dict()
# # print(type(d))
# print(type(d2), d2)



# Инвертировать словарь

# data = {"a": 1, "b": 2, "c": 3}

# print(data.items())

# new_dict = {}

# for key, val in data.items():
#     new_dict[val] = key

# print(new_dict)

# {1: "a", 2: "b", 3: "c"}


# Фильтрация словаря

products = {
    "apple": 50,
    "banana": 30,
    "orange": 70,
    "melon": 100
}

filtered_products = {}



# for key in products:
#     if products[key] > 50:
#         filtered_products[key] = products[key]

    # print(products[key])

# print(filtered_products)

# max()


# Оставь только товары дороже 50.

# products = {
#     "apple": 50,
#     "banana": 30,
#     "orange": 70,
#     "melon": 100,
#     "watermelon": 120,
#     "potato": 20
# }

# most_expnve_product_name = ""
# most_expnve_product_price = 0

# for key in products:
#     if products[key] > most_expnve_product_price:
#         most_expnve_product_name = key
#         most_expnve_product_price = products[key]

# print(most_expnve_product_name, most_expnve_product_price)

# Ключевые особенности:
# Каждый элемент состоит из ключа (key) и значения (value).
# Ключи всегда уникальны.
# Можно обращаться к значениям по ключу:
# print(mentor["name"])  # Hojiakbar
# Можно изменять, добавлять и удалять элементы.





# Обращение к элементам

# print(student["city"])

# Если ключа нет — будет ошибка.
# Чтобы избежать ошибки, можно использовать метод .get():


cart = {}

name = input("vvedite nazvaniye tovara: ")

cart["name"] = name

print(cart)


