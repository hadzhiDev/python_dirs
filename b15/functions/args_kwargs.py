# *args — это способ передать любое количество позиционных аргументов в функцию.
# Они приходят в виде кортежа (tuple).

# def greet(*args):
#     print("Аргументы:", args, type(args))

# greet("Hoji", "Ali", "Bilol")
# greet()

# *args собирает все значения, переданные без имени, в один кортеж.
# Мы можем передать 0, 2, 10 или даже 100 аргументов.






# <--------->

# **kwargs — это способ передать любое количество именованных аргументов.
# Они приходят в виде словаря (dict).


# def show_info(**kwargs):
#     print("Аргументы:", kwargs, type(kwargs))

# show_info(name="Hoji", age=20, country="Kyrgyzstan")

# **kwargs собирает пары ключ=значение в словарь.
# Мы можем передавать любое количество таких аргументов.








# <-------->

# lambda — анонимная функция

# lambda — короткая запись функции.
# Не пишем def, не даём имени, сразу возвращаем результат.

# lam = lambda x, y: x + y
# print(lam(8, 0))





# nums = [1, 2, 3, 4]
# squared = list(map(lambda x: x**2, nums))
# print(squared)




# def multiple_args(*args, **kwargumenty):
#     # print(args)
#     # print(kwargumenty)
#     return args

# res = multiple_args(12, 23, 24, 3, "Hoji", None, b=2, c=4)

# print(res, type(res))



# def some_func(a, b, c=3):

#     print(a + b + c)


# some_func(a=3, c=5)


