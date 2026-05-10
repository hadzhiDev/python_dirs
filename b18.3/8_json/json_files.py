# import json
# from json import loads, dumps


# file = open("8_json/data.json", "r")

# json_str = file.read()
# file.close()
# # print(file.read())

# python_data = loads(json_str)

# # print(python_data["name"])
# # print(python_data["stack"])

# # for stack in python_data["stack"]:
# #     print(stack)

# file_for_record = open("8_json/data.json", "w")

# python_data["last_name"] = "цвсувсувсувсу"

# json.dump(python_data, file_for_record, ensure_ascii=True, indent=4)

# file_for_record.close()



# Работа с JSON-файлами

# ensure_ascii=False → чтобы сохранить кириллицу
# indent=4 → красивый отступ


# dump и load работают с файлами,
# dumps и loads — со строками.


file = open("8_json/users.json", "r")

# print(file.read())

import json

python_list = json.load(file)

print(python_list)