# урок 1

# arr = []

# print(arr, ',', type(arr))


# nums = [2, 3, 4, 5]
# print(nums[0]) # -> 2
# print(nums[-2]) # -> 5 

# text = 'Alimov Tillo'
# print(text[-6])

# mixed = [23, 4.5, "", True, None]
# mixed2 = [65, "Python"]

# mixed3 = mixed + mixed2

# print(mixed3)

 
# nums = [
#     89, 
#     100, 
#     2323,
#     65, 
#     23
# ]

# for num in nums:
#     print("Цикл для :", num)

# print(len(nums))

# for i in range(len(nums)):
#     # print(type(i), ',', nums[i])
#     # print(i, nums[i])
#     print("Цикл для :", nums[i])


# многомерный список
matrix = [
    [12, 100, 23, 90],
    [1, 87, 332, [190, 20, -10]],
    [12, 232, 23, 87],
]
 

# print(len(matrix))
# print(matrix[1][-1][-3])


# for list in matrix:
#     # print(list)
#     for num in list:
#         print(num)


# movies = ["Intersteller", "Avengers"]


# smallest number

# nums = [2, 1, 12, 100, 23, 90, 3,]

# smallest_num = 0

# for i in range(len(nums)):
#     smallest_num = nums[i]

#     for j in range(len(nums)):
#         if smallest_num > nums[j]:
#             smallest_num = nums[j]

# print(smallest_num)


# преобразование результата из range() в список

# print(list(range(10))) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(list(range(5, 10))) # [5, 6, 7, 8, 9]
# print(list(range(0, 10, 2))) # [0, 2, 4, 6, 8]

# print(range(10))

# arr = list(range(10))

# print(len(arr)) # -> 10

# for num in arr:
#     print(num)


nums = []

new_str = '\n'.join(nums) or '3ejdcefydcyukgedc'
print(new_str)  # -> '3ejdcefydcyukgedc'