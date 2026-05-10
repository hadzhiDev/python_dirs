# Функция — это кусок кода, который выполняет определённую задачу.

# Она помогает:

# не повторять код
# делать программу понятнее
# делить программу на части


# Синтаксис

# def имя_функции():
#     код


# def say_hello():
#     print("Privet")


# say_hello()

# Написать функцию is_even(n),
# которая принимает число и возвращает True, если число чётное, иначе False.

# Пример:
# is_even(4) → True
# is_even(7) → False


# def is_even(num):
#     if num % 2 == 0:
#         print(True)
#     else:
#         print(False)

# is_even(7) # False
# is_even(10) # True


# Задача 2. Оценка студента

# Функция get_grade(score):

# 90–100 → "A"
# 80–89 → "B"
# 70–79 → "C"
# 60–69 → "D"
# меньше 60 → "F"

# score — число от 0 до 100.

# def get_grade(score):
#     if score > 90 and score < 100:
#         print("A")


# def user_info(name, age, email):
#     print(f"""
# Name: {name},
# Age: {age},
# Email: {email}
# """)
    
# user_info("Hoji", 22, "hm03.business@gmail.com")



# def check_password(password):


# Задача 3. Подсчёт стоимости заказа

# Функция:
# calculate_total(prices)

# prices — список чисел.
# Вернуть итоговую сумму.

# Если список пуст -> вернуть 0.


# def calculate_total(prices):
#     s = 0

#     for price in prices:
#         s += price

#     return s
    

# total = calculate_total([])
# print(total)


# Задача 4.
# Функция unique_elements(numbers)
# возвращает новый список без повторяющихся значений, сохраняя порядок.

# Пример:

# unique_elements([1,2,2,3,1,4]) → [1,2,3,4]

# def unique_elements(numbers):
#     new_list = []
    
#     for num in numbers:
#         if num not in new_list:
#             new_list.append(num)

#     return new_list

# res = unique_elements([12, 32, 12, 32])

# print(type(res))



languages = ['python', 'js', 'java', 'c'] 

def to_upper_case(lags): # -> ['PYTHON', 'JS', 'JAVA', "C"]
    new_list = []
    
    for lang in lags:
        new_list.append(lang.upper())

    return new_list

res = to_upper_case(languages)
print(res)