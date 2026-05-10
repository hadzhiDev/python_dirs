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


# def outer():
#     def inner():
#         return 'Hello'
#     return inner

# res = outer()
# print(res())
# x = 0

# # БАЗОВЫЙ пример
# def outer_func(): 
#     x = 10

#     def inner():
#         print(x)

#     return inner

# res = outer_func()

# res()

# Почему работает?

# outer() уже закончилась
# но inner() помнит x



# 3. Closure с параметром 

# def multiplier(n):
#     def multiply(x):
#         return x * n
#     return multiply


# double = multiplier(2)
# print(double(5)) 

# triple = multiplier(3)
# print(triple(10))


# print(triple(5))

# n сохраняется внутри функции

# multiplier(2) → создаёт n = 2
# возвращает multiply
# multiply помнит n





# TASK 1 — Counter

# Создай функцию counter():

# внутри переменная count = 0
# возвращает функцию increase()
# каждый вызов increase() увеличивает count на 1 и выводит его


# c = counter()
# c()  # 1
# c()  # 2


def counter():
    count = 0
    
    def increase():
        nonlocal count  # берем переменную из внешней функции
        count += 1
        print(count)
    
    return increase


# Проверка
c = counter()
c()  # 1
c()  # 2
c()  # 3
c()  # 4

# def counter():
#     count = 0

#     def increase():
#         print(count + 1)
#         return count + 1

#     count = increase()
#     return increase

# c = counter()
# c()  # 1
# c()  # 2
# c()  # 3