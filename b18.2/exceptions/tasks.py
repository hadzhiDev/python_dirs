# Задание 1 — Работа со списком

# Дан список:
# numbers = [10, 20, 30, 40]

# Пользователь вводит индекс.

# Программа должна:
# вывести элемент списка

# numbers = [10, 20, 30, 40]

# try:
#     index = int(input("vvedite indeks: "))
#     print(numbers[index])
#     print(10 / 0)
# except IndexError:
#     print("индекс выходит за пределы списка")
# except ZeroDivisionError:
#     print("на ноль делить нельзя")


# Задание 2 — Безопасное чтение файла

# Напишите программу, которая:
# пытается открыть файл data.txt
# если файл не существует — выводит сообщение


# try:
#     with open("nofile.txt") as f:
#         print(f.read())
#     print(10 / 0)
    
# except FileNotFoundError:
#     print("файл не найден")
# except ZeroDivisionError:
#     print("на ноль делить нельзя")


# Задание 3 — Чтение чисел из файла

# Дан файл numbers.txt, который может содержать неправильные данные:

# 10
# 20
# abc
# 40

# summ = 0

# with open("exceptions/numbers.txt") as f:
#     lines = f.read().splitlines()

#     print()

# Программа должна:
# считать только числа
# игнорировать ошибки

# while True:
#     try:
#         print("hello")
#     except KeyboardInterrupt:
#         print("Вы остановили программу с помощью клавиатуры.")
#         break
    



# Задание 5 — Работа со словарём

# Дан словарь:

# users = {
#     "admin": "1234",
#     "user": "5678"
# }

# Программа должна:
# запрашивать логин
# выводить пароль
# обрабатывать ситуацию, если пользователя нет

users = {
    "admin": "1234",
    "user": "5678"
}

try:
    login = input("admin/user: ")
    print(users[login])
except KeyError:
    print("Пользователя нет в словаре")