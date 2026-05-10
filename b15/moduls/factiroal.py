# Факториал числа n — это произведение всех целых чисел от 1 до n.


# import math


def fac(n: int):
    res = 1
    for i in range(2, n+1):
        res *= i
    return res

print(fac(12312312321312))
     