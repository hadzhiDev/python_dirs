# list — это изменяемая коллекция, в которой можно хранить сразу 
# несколько значений любого типа: числа, строки, булевые, даже другие списки.


# Как создать список

# ["Hoji", 22, "backend dev"]

names = ["Hoji", "MuhammadUmar", "Begijan", "Abdumalik", "Muhammad Said", "Muhammad Diyor"]


# Индексы и доступ к элементам

# print(names[0]) # "Hoji"
# print(names[2]) # "Begijan"
# print(names[-1]) # "Muhhamd Diyor"
# print(names[-2]) # "Muhammad Said"


# Изменение элементов

# names = ["Hoji", "MuhammadUmar", "Begijan", "Abdumalik", "Muhammad Said", "Muhammad Diyor"]
# names[0] = "Hoji2"
# names[-1] = "Muhammad Diyor2"

# print(names[0]) # Hoji2
# print(names[-1]) # Muhammad Diyor2



# Перебор элементов (for)

# for name in names:
#     print(name)



# Через индексы:

# for i in range(len(names)):
#     print(names[i])


names = ["Hoji", "MuhammadUmar", "Begijan", "Abdumalik", "Muhammad Said", "Muhammad Diyor"]


for name in names:
    print(name)

for i in range(len(names)):
    print(names[i])


# for i in range(0, len(names), 2):
#     print(names[i])

# Вложенные списки

# arrays = [
#     12, 23, [12, 23, ["Hoji", 22]]
# ]

# print(arrays[2][1])


matrix = [
    [2, 23, 43, 43, 23],
    [12, 223, 53, 56, 56],
    [1, 83, 43, 93, 68],
    [9, 34, 98, 43, 23],
]

# # print(matrix[-4][-4])

# for l in matrix:
#     for num in l:
#         print(num)

# Списки могут содержать другие списки:







# Полезные операции

a = [1, 2, 3]
b = [4, 5]

# print(a + b) # [1, 2, 3, 4, 5]
# print(a * 3) # [1, 2, 3, 1, 2, 3, 1, 2, 3]
# print(3 in b) # False