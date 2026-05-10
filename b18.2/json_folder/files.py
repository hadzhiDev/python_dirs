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






# Функция open() используется для работы с файлами.

# Она позволяет:
# открыть файл
# читать данные из файла
# записывать данные в файл
# добавлять данные в файл


# read
# file = open("/Users/hojiakbar/Downloads/IT/Back-End/Python/b18.2/json_folder/text.txt", "r")
# content = file.read()
# print(content)

# file.close()

# import json

# json_file = open("json_folder/file_json.json", 'r')
# data = json_file.read()

# python_dict = json.loads(data)
# print(type(python_dict)) # dict
# print(python_dict)

# print(type(data))


# write
file = open("text.txt", "w")
file.write("Hello, World!")
file.close()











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
