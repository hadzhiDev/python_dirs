# Зачем нужно try / except

# В реальной жизни программа может встретить ошибку (деление на ноль, неправильный ввод, файла нет и т.д.).
# Без обработки программа сломается и завершится.
# С try / except мы можем поймать ошибку и красиво обработать её.


# try:
#     # код, где может быть ошибка
# except:
#     # что делать, если ошибка произошла


# x = 10 / 0

# for i in range(5):
#     print(i)

# print("fineshed")

# try:
#     x = 10 / 1
# except:
#     print("Ne opredeleno")
# else:
#     print("No errors")
# finally:
#     print("fineshed")


# num = int(input("vvedite chislo: "))


# try:
#     num = int(input("vvedite chislo: "))
# except:
#     print("Vvedite tolko chislo !")
# else:
#     print("spasibo")
# finally:
#     print("poka")


# try:
#     num1 = int(input("vvedite pervoe chislo: "))
#     num2 = int(input("vvedite vtoroe chislo: "))
#     print(num1 // num2)
# except ZeroDivisionError:
#     print("Деление на ноль")
# except ValueError:
#     print("Ошибка")



# names = ["Hoji", "Ali", "Alihan1", "Alihan2"]

# try:
#     print(print(names[""]))
# except TypeError:
#     print("Нет такого элемента")
# except:
#     print("Ошибка")



# try:
#     pass

import json1
