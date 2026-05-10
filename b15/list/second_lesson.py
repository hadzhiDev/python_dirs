# изменить элементы списка
# list1 = ["Jahongir", "Abdurahman", "Islam"]
# print(list1)

# list1[2] = "Islam2"
# print(list1[2])



# print(list1)

# list2 = list1

# print(list2)

# list1[2] = "Islam2"

# print(list2)

# fibonacci

# a = 0
# b = 1

# c = 0

# arr = []

# for i in range(1, 14):
#     c = a + b
#     a = b
#     b = c
#     arr.append(c)
#     print("a + b = ", c, "| a = ", b, "| b = ", c )


# print(arr)




# arr = ['b', 'c', '5', '23', '43', 'd', '234', '23423', '123', '123']

# first_half = arr[:len(arr) // 2]
# second_half = arr[len(arr) // 2:]

# print(type(len(arr) / 2), len(arr) / 2)

# print(first_half)
# print(second_half)






num1 = int(input("Введите число для заполнения внутренний части матрицы: "))
num2 = int(input("Введите число для заполнения внешней части периметра матрицы: "))

squer = ''

for i in range(10):
    line = '\n'
    for j in range(10):
        if i == 0 or i == 9 or j == 0 or j == 9:
            line += f'{num2} '
        else :
            line += f'{num1} '
    squer += line

print(squer)