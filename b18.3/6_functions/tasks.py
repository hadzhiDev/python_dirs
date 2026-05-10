# Задание 1 — Переворот строки

# Создайте функцию, которая возвращает строку наоборот.


# Задание 2 — Самое длинное слово

# Функция должна принимать предложение и возвращать самое длинное слово.


# Задание 3 — Замена слов

# Создайте функцию:

# def replace_word(text, old, new):

# Функция должна заменять слово в строке.


# Задание 4 — Мини статистика списка

# Функция должна возвращать:

# минимальное число
# максимальное число
# среднее число


# def statistics(numbers):
#     min_num = numbers[0]
#     max_num = numbers[0]

#     for number in numbers:
#         if number < min_num:
#             min_num = number
#         if number > max_num:
#             max_num = number

#     return min_num, max_num, sum(numbers) // len(numbers)


# res = statistics([3, 45, 5, 6 , 10])

# print(res[0])
# print(res[1])
# print(res[2])
# print(type(res))





# Задание 1 — Разбор полного имени

# Создайте функцию:

# def split_full_name(full_name):


# Функция должна:

# принимать строку
# возвращать имя и фамилию отдельно
# игнорировать лишние пробелы

# Пример:
# "  Hoji Muhammad  " → ["Hoji", "Muhammad"]


# full_name = "  Hoji Muhammad  "

# def split_full_name():
#     full_name = full_name.strip()
    

# split_full_name()




def check_number(number):
    left_part = number[:3]
    right_part = number[3:]

    left_part_sum = 0
    right_part_sum = 0

    for num in left_part:
        left_part_sum += int(num)

    for num in right_part:
        right_part_sum += int(num)

    return left_part_sum == right_part_sum

number = input("vvedite nomer bileta: ")

if check_number(number):
    print("Lucky Ticket!")
else:
    print("Unlucky Ticket")
