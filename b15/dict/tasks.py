# data = dict()

# items1 = input("Введите ключ и значение: ")

# data[items1.split(' ')[0]] = items1.split(' ')[1]

# items2 = input("Введите ключ и значение: ")

# data[items2.split(' ')[0]] = items2.split(' ')[1]

# items3 = input("Введите ключ и значение: ")

# data[items3.split(' ')[0]] = items3.split(' ')[1]

# for key, value in data.items():
#     print(key, "--", value)




# CRUD

telephones = [
    {
        "model": "iPhone 13 pro",
        "brand": "Apple",
        "price": 1199,
        "quantity": 5,
    },
    {
        "model": "iPhone 14 pro",
        "brand": "Apple",
        "price": 1199,
        "quantity": 2,
    },
    {
        "model": "iPhone 15 pro",
        "brand": "Apple",
        "price": 1299,
        "quantity": 10
    }
]


while True:
    action = int(input("""
Выберите действие:
    1. create,
    2. read
    3. update
    4. delete
    5. exit
"""))

    if action == 2:
        telephones_list = ''
        for index, telephone in enumerate(telephones):
            phone_str = f"\n{index + 1}) \n"
            for key, val in telephone.items():
                phone_str += f"{key}: {val} \n"
            telephones_list += phone_str

        print(telephones_list)
        

    # elif action == 



# phone = {
#     "model": "iPhone 13 pro",
#     "brand": "Apple",
#     "price": 1199,
#     "quantity": 5,
# }

# print(phone.items())