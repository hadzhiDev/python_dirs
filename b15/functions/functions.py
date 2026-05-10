# функции высшего порядка

# «В Python есть специальные функции, которые могут принимать другую функцию как аргумент.
# Это удобно, когда нужно быстро обработать список — отфильтровать, преобразовать, объединить и т.д.»


# lambda — анонимная функция
# Что делает: Создаёт маленькую функцию прямо внутри кода без def.

# полезно: Когда функция нужна один раз и писать её отдельно нет смысла.

# def multiply(x):
#     return x * x

# res = multiply(5)

# print(res)

# square = lambda x: x * x
# res = square(5)
# print(res) 

# # Вместе с map:
# nums = [1, 2, 3, 4]
# result = map(lambda x: x * x, nums)
# print(list(result))  # [1, 4, 9, 16]



# zip() — объединяет несколько последовательностей
# Что делает: Берёт первый элемент из каждого списка и делает из них кортеж, потом второй, и так далее.

# Зачем: Удобно, когда у тебя есть несколько списков, которые логически связаны.

# Если списки разной длины — zip возьмёт только по длине самого короткого.


# names = ["Hojiakbar", "Asadbek", "Tillo", ]
# ages = [21, 21, 33]
# names2 = ["Hoji", "Asad", "Till2"]

# zipped = zip(names, ages, names2)
# print(list(zipped))  # [('Hojiakbar', 21), ('Asadbek', 21), ('Tillo', 33)]



# filter() — фильтрует элементы по условию
# Что делает: Оставляет только те элементы, для которых функция возвращает True.

# numbers = [1, 2, 3, 4, 5, 6]

# def is_even(x):
#     return x % 2 == 0

# result = filter(is_even, numbers)
# print(list(result))  # [2, 4, 6]


# task:
# names = ["Ali", "Vali", "Sami"]
# ages = [20, 21, 19]

# # Используя zір, создай список строк вида: "Ali is 20 years old"

# # ["Hoji is 22 years old", "Begijan is 21 years old", "Asadbek is 22 years old"]



# map() — применяет функцию ко всем элементам списка
# Что делает: Пробегает по всем элементам и применяет одну и ту же функцию.

# Зачем: Чтобы не писать циклы, а делать преобразования компактно.

numbers = [1, 2, 3, 4]

def square(x):
    return x * x

result = map(square, numbers)

print(list(result))  # [1, 4, 9, 16]

# new_arr = []
# for num in numbers:
#     new_arr.append(square(num)) 

# print(new_arr)



languages = ["python", "java", "c++", "javascript", "go"]

mapped = map(lambda x: (x, len(x)), languages)
# print(list(mapped))

filtered = filter(lambda x: x[1] > 3, mapped)
# print(list(filtered))

nums = [12, 2342, 34, 12]
sorted_languages = sorted(filtered, key=lambda x: x[1], reverse=True)

print(sorted(nums))