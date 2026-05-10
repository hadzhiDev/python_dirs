# Замыкание — это функция, которая “помнит” переменные
# из внешней функции, даже после её завершения

# Проще:

# внешняя функция создаёт данные
# внутренняя функция их запоминает


# Зачем это нужно?

# Иногда нам нужно:
# сохранить значение
# и использовать его позже
# без глобальных переменных


# name = "Hoji"

# def check():
#     name = "Ali"
#     # print(name)

# check()

# print(name)


# def outer(name):
#     # print(name)
#     def inner(age):
#         print(name, age)

#     return inner

# res = outer("Muaz")
# res(14)






# 2. Closure (Замыкание) с параметром 

def multiplier(n):
    def multiply(x):
        return x * n
    return multiply


double = multiplier(2)
print(double(5)) 

triple = multiplier(3)
print(triple(10))





