# Теория о циклах

# 1. Цикл while

# Цикл while выполняет блок кода, пока условие истинно (True).
# Если условие становится False — цикл останавливается.

# while условие:
    # действия

# i = 0

# while i < 10:
#     print("True", i)
#     i = i + 1
    


num = 11

# print(num % 2 == 0)





# 2. Цикл for

# Цикл for перебирает (повторяет действия) для каждого 
# элемента в последовательности например: (строка, список, range).


# for переменная in последовательность:
    # действия

# for letter in "hojiakbar":
#     print(letter)


# for num in range(0, 10, 1):
#     print(num)

# for i in range(1, 15, 3):
#     print(i)

# print(list(range(5, 10, 2)))

# print(range(10))

# Функция range()

# range() создаёт последовательность чисел, которую можно использовать в for.


# range(start, stop, step)

# | Аргумент | Значение                         | По умолчанию |
# | -------- | -------------------------------- | ------------ |
# | start    | откуда начать                    | 0            |
# | stop     | до какого числа (не включая его) | обязательно  |
# | step     | шаг (через сколько считать)      | 1            |

# range(1, 10, 2)


# 3. Отличие while и for

# while — когда мы не знаем заранее, сколько повторений (работает до выполнения условия).
# for — когда мы знаем количество повторений или хотим пройти по последовательности.



# for num in range(10):
#     if num == 5:
#         break
#     # if num % 2 == 0:
#     #     continue
#     print(num)



for num in range(10):
    print("num: ", num)


# break и continue
# break — прерывает цикл полностью.

# example
# for i in range(10):
#     if i == 5:
#         break= 


# continue — пропускает текущую итерацию и переходит к следующей.

# example
# for i in range(10):
#     if i == 5:
#         continue
#     print(i)
# 0, 1, 2, 3, 4, 6, 7, 8, 9


# s = "hoji " + "Back-End" + " " + "developer"

# print(s)


# for s in "Python":
#     print(s)
#     if s == "P":
#         print("This is P")


# a_count = 0

# for letter in "banana":
#     if letter == "a":
#         a_count += 1

# print(a_count)


# summa = 0

# for odd_num in range(1, 100, 1):
#     # summa = summa + odd_num
#     summa += odd_num

# print("summa: ", summa)

# for (let i = 0; i <= 100; i++){

# }
