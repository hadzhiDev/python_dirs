# Словарь (dict) — это неупорядоченная коллекция пар

# key- value


mentor = {
    "name": "hojiakbar",
    "age": 22,
    "position": "Back-End",
    "email": "hadzhi.00703@gmail.com",
    "phone_number": "+996556113007",
    "username": "hadzhi17",
    "stack": [
        "html",
        "css",
        "javaScript",
        "python",
        "SQL",
    ],
    "balance": 1500.98,
} 


for key in mentor:
    print(mentor[key])

# print(mentor["name"])
# mentor["stack"] += ["C"]

# print(mentor["stack"])

# print(mentor["balance"])
# print(mentor["name"])
# print(mentor["stack"])
# print(mentor["position"])

# mentor = {
#     "name": "hojiakbar",
# }

# mentor["name"] = "hojiakbar2"

# print([
#         "html",
#         "css",
#         "javaScript",
#         "python",
#         "SQL",
#     ] + ["c"])







# Ключевые особенности:
# Каждый элемент состоит из ключа (key) и значения (value).
# Ключи всегда уникальны.
# Можно обращаться к значениям по ключу:
# print(mentor["name"])  # Hojiakbar
# Можно изменять, добавлять и удалять элементы.


