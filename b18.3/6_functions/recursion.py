# Рекурсия — это процесс, при котором функция или алгоритм 
# вызывает саму себя внутри собственного кода для решения задачи


# def factorial(n):
#     res = 1
#     for number in range(2, n+1):
#         res *= number

#     return res

# print(factorial(6))


def factorial_with_recursion(n):
    if n == 1:
        return n
    return n * factorial_with_recursion(n-1)

print(factorial_with_recursion(5))


# def rj(start, stop):
#     if start == stop:
#         return []
#     return [start] + rj(start+1, stop)
    


# print(rj(0, 10))
# print(list(range(0, 5)))





















# def rj(n, stop):
#     if n == stop:
#         return []
#     return [n] + rj(n + 1, stop)

# print(rj(0, 10))