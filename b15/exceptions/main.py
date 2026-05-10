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
#     x = 10 / 0
# except:
#     print("Ошибка: нельзя делить на ноль!")

# for i in range(5):
#     print(i)

# print("fineshed")

# num = int(input("Введите число: "))

# try:
#     num = int(input("Введите число: "))
#     print("Ваше число:", num)
# except:
#     print("Ошибка: нужно ввести именно число!")
# else:
#     print("Всё прошло хорошо")
# finally:
#     print("Это выполнится всегда")



# Конкретные типы ошибок
# try:
#     num = int("abc")
#     10 / 0
# except ZeroDivisionError:
#     print("Ошибка: число не может делиться на ноль")
# except ValueError:
#     print("Ошибка: строку нельзя преобразовать в число!")


num = 0 

try:
    if num == 0:
        pass
    print(True)
except IndentationError:
    print("Ошибка синтаксиса: проверьте код на ошибки") 




# else и finally

# else: выполняется, если ошибки не было
# finally: выполняется всегда (например, закрыть файл)

# try:
#     x = 5 // 1
#     print(x)
# except ZeroDivisionError:
#     print("Ошибка деления на ноль")
# else:
#     print("Всё прошло хорошо")
# finally:
#     print("Это выполнится всегда")



# Что такое raise

# raise используется, когда ты сам хочешь вызвать ошибку в определённых ситуациях.
# Это нужно, если в твоей программе данные неправильные или что-то пошло не так.


# raise ТипОшибки("Сообщение об ошибке")


# def check_age(age):
#     if age < 0:
#         raise ValueError("Возраст не может быть отрицательным!")
#     return f"Возраст: {age}"

# print(check_age(20))   # всё норм
# print(check_age(-5))   # вызовет ValueError



# def divide(a, b):
#     if b == 0:
#         raise ZeroDivisionError("Деление на ноль запрещено!")
#     return a / b

# print(divide(10, 2))
# print(divide(10, 0))   # ошибка


