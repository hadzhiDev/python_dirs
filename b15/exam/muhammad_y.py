def is_anagram(word1, word2):
    if sorted(word1) == sorted(word2):
        print(True)
    else:
        print(False)

print(is_anagram("listen", "silent"))





# matrix = [
#   [2, 7, 6, 1],
#   [9, 5, 1, 1],
#   [4, 3, 8, 2]
# ]


# print(matrix)

# if sum(matrix[0]) == sum(matrix[1]) and sum(matrix[0]) == sum(matrix[2]) and sum(matrix[1]) == sum(matrix[2]):
#     pass

# else:
#     print(False)

    
# matrix_col_1 = matrix[0][0] + matrix[1][0] + matrix[2][0]
# matrix_col_2 = matrix[0][1] + matrix[1][1] + matrix[2][1]
# matrix_col_3 = matrix[0][2] + matrix[1][2] + matrix[2][2]


# if matrix_col_1 == matrix_col_2 and matrix_col_1 == matrix_col_3 and matrix_col_2 == matrix_col_3:
#     pass

# else:
#     print(False)


# matrix_diag_l2r = matrix[0][0] + matrix[1][1] + matrix[2][2]
# matrix_diag_r2l = matrix[0][2] + matrix[1][1] + matrix[2][0]


# if matrix_diag_l2r == matrix_diag_r2l:
#     print(True)

# else:
#     print(False)







# def file_statistics(filename):
#     with open(filename) as f:
#         text = f.read()

#     lines = text.count("\n") + 1 if text else 0

#     words = text.split()

#     unique_words = set(words)

#     print(f'Number of lines: {lines}')
#     print(f'Number of words: {len(words)}')
#     print(f'Number of unique words: {len(unique_words)}')
#     print(f'Unique words: {unique_words}')


# file_statistics('/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/b15/exam/data.txt')








# def prime_factors(n):
#     factors = []
#     divisor = 2
#     while n > 1:
#         while n % divisor == 0:   
#             factors.append(divisor)
#             n //= divisor         
#         divisor += 1
#     return factors

# print(prime_factors(34))









def hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Переместить диск 1 со стержня {source} на стержень {target}")
        return
 
    hanoi(n-1, source, auxiliary, target)
    
    print(f"Переместить диск {n} со стержня {source} на стержень {target}")
  
    hanoi(n-1, auxiliary, target, source)

hanoi(3, "A", "C", "B")