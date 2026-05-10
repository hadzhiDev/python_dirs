# def is_anagram(word1, word2):
#     if (sorted (word1) == sorted(word2)):
#         print(True)
#     else:
#         print(False)

# is_anagram("listen", "silently")
# is_anagram("hello", "world")
   



# def is_magic_square(matrix):
#     n = len(matrix)
#     target = sum(matrix[0])

#     for i in range(n):
#         row_sum = 0
#         for j in range(n):
#             row_sum += matrix[i][j]
#         if row_sum != target:
#             return False

#     for j in range(n):
#         col_sum = 0
#         for i in range(n):
#             col_sum += matrix[i][j]
#         if col_sum != target:
#             return False

#     main_diag = 0
#     for i in range(n):
#         main_diag += matrix[i][i]
#     if main_diag != target:
#         return False

#     sec_diag = 0
#     for i in range(n):
#         sec_diag += matrix[i][n - 1 - i]
#     if sec_diag != target:
#         return False

#     return True

# square = [
#   [2, 7, 6],
#   [9, 5, 1],
#   [4, 3, 8]
# ]

# print(is_magic_square(square))




# import string

# with open("data.txt", "w") as f:
#     f.write("Привет!\n")
#     f.write("Это файл\n")
#     f.write("Как дела.\n")

# def file_statistics(filename):
#     with open(filename, "r", encoding="utf-8") as f:
#         lines = f.readlines()

#     num_lines = len(lines)
#     words = []

#     for line in lines:
#         line_clean = line.translate(str.maketrans("", "", string.punctuation)).lower()
#         words.extend(line_clean.split())

#     num_words = len(words)
#     num_unique_words = len(set(words))

#     return num_lines, num_words, num_unique_words

# lines, words, unique = file_statistics("data.txt")
# print(f"Строк: {lines}")
# print(f"Слов: {words}")
# print(f"Уникальных слов: {unique}")








# def prime_factors(n):
#     factors = []
#     d = 2
#     while d * d <= n:
#         while n % d == 0:
#             factors.append(d)
#             n //= d
#         d += 1
#     if n > 1:
#         factors.append(n)
#     return factors

# print(prime_factors(64)) 








def hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Переместить диск 1 со стержня {source} на стержень {target}")
        return
    hanoi(n - 1, source, auxiliary, target)
    print(f"Переместить диск {n} со стержня {source} на стержень {target}")
    hanoi(n - 1, auxiliary, target, source)

    print(auxiliary + target + source)

hanoi(3, 'A', 'C', 'B')

