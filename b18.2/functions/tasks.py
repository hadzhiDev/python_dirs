# Задача 4.
# Функция unique_elements(numbers)
# возвращает новый список без повторяющихся значений, сохраняя порядок.

# Пример:

# unique_elements([1,2,2,3,1,4]) → [1,2,3,4]

# def unique_elements(numbers):
#     new_list = []
#     for num in numbers:
#         if new_list.count(num) == 0:
#             new_list.append(num)
            
#     return new_list
# res = unique_elements([1,2,2,3,1,4]) # -> [1,2,3,4]
# print("result: ",  res)



# strs = ["1", "23", "13"]

# def str_to_int(s):
#     return int(s)

# print(strs)
# res = map(str_to_int, strs)
# print(list(res))


languages = ['python', 'js', 'java', 'c']
res = ['PYTHON', 'JS', 'JAVA']

def to_upper_case(lang):
    return lang.upper()


# fiter()
nums = [23, 43, 10, 20] # -> [10, 20]