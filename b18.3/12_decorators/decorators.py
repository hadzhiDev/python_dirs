# 1. Декоратор — это функция, которая улучшает другую функцию,
# не изменяя её код


user = {
    "name": "Said",
    "is_admin": False
}


user2 = {
    "name": "Begijon",
    "is_admin": True
}


# def check_admin(func):
#     def inner(u):
#         if u["is_admin"]:
#             print("Welcome, admin!")
#             func()
#         else:
#             print("Доступ запрещен. Только для администраторов.")
#     return inner


# def hallo():
#     print("Hello, World!")


# res = check_admin(hallo)
# # res(user)

# res(user2)



# def take_photo():
#     print("camera snyala")

# # take_photo()

# from time import sleep

# def set_timer(func):
#     def inner(seconds):
#         for i in range(seconds, 0, -1):
#             print(i)
#             sleep(1)

#         func()

#     return inner


# res = set_timer(take_photo)
# res(10)

# print()




# Создай декоратор:
# my_decorator

# Задача:
#  • перед выполнением функции выводить:
# Start

# после выполнения:
# End





# Start
# camera snyala
# End


# def decorator(func):
#     def inner():
#         print("Start")
#         func()
#         print("End")
#     return inner

# @decorator
# def take_photo():
#     print("camera snyala")

# take_photo()



# def take_photo():
#     print("camera snyala")

# res = decorator(take_photo)
# res()





# Логирование имени функции

# Создайte декоратор:
# @logger

# Задача:
#  • выводить имя функции перед её выполнением

# Пример:
# Calling function: add


def add():
    pass

print(add.__name__)