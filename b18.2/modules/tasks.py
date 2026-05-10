#random
# 1. Сгенерировать пароль длиной 8 символов (буквы и цифры).

# OS
# 2. Вывести список всех файлов в текущей папке.

import random

password = ''
letters = 'qwertyuiopasdfghjklzxcvbnm'

for i in range(8):
    if i % 2 == 0:
        symbol = str(random.randint(1, 9))
        password += symbol
    else:
        symbol = random.choice(letters)
        password += symbol

print(password)


# OS
# 2. Вывести список всех файлов в текущей папке.

import os

print(os.listdir())


# 3. Написать программу, которая создаёт папку test, а потом удаляет её.

import time

os.mkdir("test")
print("test was created !")

time.sleep(10)

os.system("rmdir test")
print("test was deleted !")






