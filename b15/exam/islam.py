# Анаграммы

# Напиши функцию is_anagram(word1, word2), которая проверяет, являются ли два слова анаграммами.
# Пример:
# is_anagram("listen", "silent") → True
# is_anagram("hello", "world") → False




# def is_anagram(word1,word2):
#     return sorted(word1.lower()) == sorted(word2.lower())

# print(is_anagram("listen", "silent"))  
# print(is_anagram("hello", "world"))    
#_______________________________________________________________________________________________________


# 2. Магический квадрат

# Проверь, является ли двумерный список (матрица) магическим квадратом.
# Магический квадрат — это матрица, где суммы чисел по строкам, столбцам и диагоналям равны.

# Пример:
# [
#   [2, 7, 6],
#   [9, 5, 1],
#   [4, 3, 8]
# ]
# # → True


# def is_magic(matrix):
#     n = len(matrix)
#     s = sum(matrix[0]) 

#     for row in matrix:
#         if sum (row) != s:
#             return False 

        
#     for col in range(n):
#         if sum(matrix[row][col] for row in range(n)) != s:
#             return False
        
#     if sum(matrix[i][i] for i in range(n)) != s:
#         return False
    
# magic = [
#   [2, 7, 6],
#   [9, 5, 1],
#   [4, 3, 8]
# ]

# print(is_magic(magic))  

# ____________________________________________________________


# 4. Числа и разложение

# Напиши функцию prime_factors(n), которая принимает число n и возвращает список его простых множителей.
# Пример:
# prime_factors(84) → [2, 2, 3, 7]


def prime_factors(n):
    result = []
    d = 2
    
    while n > 1:
        if n % d == 0:
            result.append(d)
            n  = n // d 
        else:
            d = d + 1
    return result

print(prime_factors(84))

#________________________________________________________________________________

# . Рекурсия: Ханойская башня

# Напиши рекурсивную функцию hanoi(n, source, target, auxiliary), которая выводит шаги решения задачи о Ханойских башнях.

# Пример (n=3):
# Переместить диск 1 со стержня A на стержень C
# Переместить диск 2 со стержня A на стержень B
# ...




# def hanoi(n, source, target, auxiliary):
#     if n == 1:
#         print("Переместить диск 1 со стержня", source, "на стержень", target)
#     else:
#         hanoi(n - 1, source, auxiliary, target)
#         print("Переместить диск", n, "со стержня", source, "на стержень", target)
#         hanoi(n - 1, auxiliary, target, source)

# hanoi(3, "A", "C", "B")