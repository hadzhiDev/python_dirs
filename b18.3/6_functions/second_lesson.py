# Разница между параметром и аргументом

# Параметр — переменная внутри функции
# Аргумент — значение которое передаётся



# def show_name(name, age):
#     print(f"{name}, {age}")


# show_name("Hojiakbar", 22)


# Что делает return?

# return возвращает результат функции.




# Локальные переменные

# Переменные внутри функции работают только внутри неё.

# num = 8

# def test():
#     x = 5
#     print(num)

# print(x)


# Глобальные переменные

# Переменные вне функции доступны везде.


# def outer_fun():
#     def inner_func(a, b):
#         return a + b

#     return inner_func


# result = outer_fun()


# print(result(5, 7))


# def some_func():
#     print("Hello")

# res = some_func()
# print(res)



# def func_with_args(a, b, c, d=7):
#     return a, b, c, d

# print(func_with_args(4, 4, 3))


def func_with_args(a, b, c=4):
    return a, b, c

print(func_with_args(b=10, a=4, c=3))