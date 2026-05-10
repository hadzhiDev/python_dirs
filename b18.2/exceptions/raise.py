# Что такое raise?

# raise используется для ручного вызова (выбрасывания) ошибки.


# Обычно ошибки возникают сами:

# 10 / 0

# Но иногда программисту нужно самому вызвать исключение.



# age = int(input("vvedite vozrast: "))

# if age < 0:
#     raise ValueError("Возраст не может быть отрицательным")


# Зачем нужен raise?

# Он используется когда:

# данные неправильные
# логика программы нарушена
# нужно остановить выполнение
# нужно создать собственные ошибки


# Повторное выбрасывание ошибки

# try:
#     10 / 0
# except ZeroDivisionError:
#     print("Ошибка")
#     raise


users = ["cristiano", 'hadzhi17',]

username = input("Введите имя пользователя: ")

if username in users:
    raise ValueError("Пользователь уже существует")


users = [
    {
        "username": "cristiano",
        "password": "12345678"
    },
    {
        "username": "hadzhi17",
        "password": "12345678"
    }
]




# Создание собственных ошибок
# class InvalidAgeError(Exception):
#     pass


# age = -10

# if age < 0:
#     raise InvalidAgeError("Возраст не может быть отрицательным")
