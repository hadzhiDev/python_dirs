# list — это изменяемая (mutable) коллекция, в которой можно хранить сразу 
# несколько значений любого типа: числа, строки, булевые, даже другие списки.


# Как создать список

# l = []
# l = list()
# l = [123, "Python", True, False, 123.43]

# l = list("b16")
# print(type(l))

# print(l)


# Индексы и доступ к элементам (Можно использовать отрицательные индексы)

l = [123, "Python", True, False, 123.43]

# print(l[0]) # 123
# print(l[-2]) # 123.43


# Изменение элементов
l = [123, "Python", True, False, 123.43, "Js"]

# print(l)
# l[1] = "JS"
# l[2] = False

# print(l)
l.append("Hoji")




# Перебор элементов (for)

numbers = [2, 3, 4, 6]
summ = 0

for num in numbers:
    summ += num

print(summ) # 15


# Через индексы:

# for i in range(len(numbers)):
#     print(numbers[i], i)



# Вложенные списки

# Списки могут содержать другие списки:


# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(matrix[1][2])




# Полезные операции

a = [1, 2, 3]
b = [4, 5]

# print(a + b) # [1, 2, 3, 4, 5]
# print(a * 3) # [1, 2, 3, 1, 2, 3, 1, 2, 3]
# print(3 in b) # False