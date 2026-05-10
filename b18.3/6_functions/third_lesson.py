# 1 task olipics






# 2 task is_prime(n)
# Функция проверяет:

# простое ли число

# is_prime(7) → True
# is_prime(10) → False

# Простое число делится только на 1 и само себя

# def is_prime(n):
#     for number in range(2, n):
#         if n % number == 0:
#             return False 
#     return True

# print(is_prime(4))
# print(is_prime(5))
# print(is_prime(9))
# print(is_prime(15))














# 3 task factorial(n)

# Напиши функцию, которая:

# возвращает факториал числа

# factorial(5) → 120


# Можно без рекурсии (через цикл)



max1 = 0
max2 = 0

nums = [98, 23, 87, 68, 12]

for num in nums:
    if num > max1:
        max1 = num

for num in nums :
    if num > max2 and num < max1:
        max2 = num

print(max1)
print(max2)