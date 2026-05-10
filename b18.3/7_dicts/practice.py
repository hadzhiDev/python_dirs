# dict.clear() - очищает словарь

d = {"name": "Mustafa", "last_name": "Kadyrzhanov"}
# print(d)
# d.clear()
# print(d)


# dict.copy() - возвращает копию словаря.

# d2 = d

# d2["name"] = "Mustafa2"

# print(d)



# dict.fromkeys(seq[, value]) - создает словарь с ключами из seq и значением value (по умолчанию None).


# names = ["Hoji", "Begijan", "Tillo aka"]

# d = {}.fromkeys(names, "IT")

# print(d)



# dict.get(key[, default]) - возвращает значение ключа, но если его нет, не бросает исключение, 
# а возвращает default (по умолчанию None).


# d = {"name": "Mustafa", "last_name": "Kadyrzhanov"}


# print(d["age"])
# # print(d["age"])
# # print(d.get("last_name"))
# print(d.get("age", 14))


# dict.items() - возвращает пары (ключ, значение).


# d = {"name": "Mustafa", "last_name": "Kadyrzhanov"}

# items = d.items()

# for key, val in d.items():
#     print(key, val)

# print(items)


# dict.keys() - возвращает ключи в словаре.

# d = {"name": "Mustafa", "last_name": "Kadyrzhanov"}

# keys = d.keys()

# for key in d.keys():
#     print(d[key])

# print(keys)


# dict.pop(key, default) - удаляет ключ и возвращает значение. Если ключа нет, 
# возвращает default (по умолчанию бросает исключение).

my_info = {
    "name": "Tillo",
    "postion": "CEO",
    "age": 29,
}

# popped_item = my_info.pop("last_name", "Alimov")

# # print(my_info)
# print(popped_item)


# dict.popitem() - удаляет и возвращает пару (ключ, значение). 
# Если словарь пуст, бросает исключение KeyError. Помните, что словари неупорядочены.

my_info = {
    # "name": "Tillo",
    # "postion": "CEO",
    # "age": 29,
}

# removed_items = my_info.popitem()

# print(removed_items)
# print(my_info)


# dict.setdefault(key[, default]) - возвращает значение ключа, 
# но если его нет, не бросает исключение, а создает ключ со 
# значением default (по умолчанию None).

my_info = {
    # "name": "Tillo",
    "postion": "CEO",
    "age": 29,
}


# value = my_info.setdefault("name",)

# print(value)


# dict.update(other) - обновляет словарь, добавляя пары 
# (ключ, значение) из other. Существующие ключи перезаписываются. 
# Возвращает None (не новый словарь!).


car = {
    "model": "avante 4",
    "brand": "hyundai",
    "country": "Korea",
    "year": 2010,
    "color": "white"
}

# car.update({"volume": 1.6, "model": "avante 5"})
# print(car)


# dict.values() - возвращает значения в словаре.

list_of_values = car.values()

print(list_of_values)

