""""
Задача 3. Максимум
Найти максимальное число в списке без max().
"""

# numbers = [3, 6, 7, 8, 0, -1, 19, 18]

# mx = numbers[0]
# print(mx)

# for num in numbers:
#     if mx < num:
#         mx = num

# print(mx)


"""
Задача 4. Количество положительных

Подсчитать, сколько в списке положительных чисел.
"""

# numbers = [3, -6, 7, -8, 0, -1, 19, -4]

# positive_count = 0

# for num in numbers:
#     if num > 0:
#         positive_count += 1

# print(positive_count)



# matrix = [
#     [-2, 23, -43, 43, 23],
#     [12, 223, -53, 56, 56],
#     [1, -83, 43, -93, 68],
#     [9, 34, 98, -43, 23],
# ]




# numbers = [3, 6, 7, 8, 0, 1, 19, 4]

# for num in numbers:
#     if num % 2 == 0:
#         print(num)

# matrix = [
#     [2, 23, 43, 43, -22],
#     [12, -223, 53, 56, 56],
#     [1, 83, 43, -93, 68],
#     [9, -34, -98, 43, 23],
# ]





# names = []

# i = 0
# while i < 10:
#     names.append("Hoji")
#     i += 1

# print(names)






# Задача 1. Добавление элементов

# Дан пустой список.
# Добавить в него числа от 1 до 5 с помощью append().

# Задача 2. Добавление в начало

# Дан список чисел.
# Добавить число 0 в начало списка используя insert().

# Задача 3. Объединение списков

# Даны два списка.
# Объединить их в один список используя extend().

# Задача 4. Копия списка

# Создать копию списка так,
# чтобы изменения в копии не влияли на оригинал.







# Задача 5. Удаление элемента

# Удалить число 5 из списка с помощью remove().

# Задача 6. Удаление по индексу

# Удалить последний элемент списка используя pop().

# Задача 7. Очистка

# Очистить список полностью используя clear().

# Задача 8. Безопасное удаление

# Удалить число x из списка ТОЛЬКО если оно существует,
# иначе вывести "Элемент не найден"

l = ["Hoji", "Begijan"]

for_deletion = "edced"

if l.count(for_deletion):
    l.remove(for_deletion)
    print("element byl udalen")
else:
    print("Элемент не найден")



# Задача 9. Очистка дубликатов 

# Дан список с повторяющимися значениями.
# Удалить дубликаты сохранив порядок элементов.

# Разрешено: append, count.

# l = [2, 3, 4, 5, 2, 4]
# new_list = []

# for num in l:
#     if new_list.count(num) == 0:
#         new_list.append(num)

# print(new_list)




# nums = [21, 32, 43, -1, 43, -12, -21, 65, 43, -21, -45]

# min_value = nums[0]

# for num in nums:
#     if num < min_value:
#         min_value = num

# position = nums.index(min_value)

# print("min val: ", min_value)
# print("min val's index: ", position)



# days = ["П", "В", "С", "Ч", "П", "С", "В"]

# temps = []

# for day in days:
#     temp = float(input(day + ": "))
#     temps.append(temp)

# avarage = sum(temps)

# print("", avarage // 7)



# nums = [23, 43, 43, 53, 34, 23]

# num = int(input("vvedite chislo: "))


# exists = nums.count(num)

# if exists:
#     print("nomer", nums.index(num))
# else:
#     print(num, "ne v spiske")



"""
Задание 3

Дан список:

nums = [1, 2, 3, 4, 5, 6]

Создайте новый список, где элементы будут чередоваться:
один элемент с начала
один элемент с конца
следующий с начала
следующий с конца

Результат должен выглядеть так:
[1, 6, 2, 5, 3, 4]
"""

nums = [1, 2, 3, 4, 5, 6]

res = []

for i in range(len(nums) // 2):
    res.append(nums[i])
    res.append(nums[-(i+1)])

print(res)