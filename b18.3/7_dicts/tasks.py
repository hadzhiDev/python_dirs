# # Оставь только товары дороже 50.

# products = {
#     "apple": 50,
#     "banana": 30,
#     "orange": 70,
#     "melon": 100,
#     "watermelon": 120,
#     "potato": 20
# }

# new_ditc = {}

# for key in products:
#     # print(products[key])
#     if products[key] > 50:
#         new_ditc[key]= products[key]

# print(new_ditc)



# student = {"name": "Mustafa"}
# print(student)

# student["age"] = 13
# print(student)





# У нас есть два словаря:

old = {"a": 1, "b": 2, "c": 3, "t": 10}
new = {"b": 2, "c": 4, "d": 5}

# Они описывают состояние данных до и после изменений.

# Что нужно получить (что требуется)

# Мы хотим понять:
# Какие элементы добавились
# Какие элементы удалились
# Какие элементы изменились

# И представить результат в таком виде:

{
  "added": {"d": 5},
  "removed": {"a": 1},
  "changed": {"c": (3, 4)}
}


old = {"a": 1, "b": 2, "c": 3, "t": 10}
new = {"b": 2, "c": 4, "d": 5}

changes = {
    "added": {},
    "removed": {},
    "changed": {},
}

for key in new:
    if key not in old:
        changes["added"][key] = new[key]

print(changes)