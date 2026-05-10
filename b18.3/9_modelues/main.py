# Модуль — это файл с готовыми функциями, которые можно использовать в программе.


# math (математика). 
import math


# print(math.sqrt(64)) # 4 # sqrt — это квадратный корень числа.
# print(math.pow(2, 3),)  # 16.0
# print(20 * math.pi)  # 3.14159...
# print(math.factorial(6)) # 120 № Факториал числа — это произведение всех целых чисел от 1 до этого числа.


# Используется для математики, геометрии, алгоритмов.



# random Используется для случайных значений.
import random

# print(random.randint(10, 99))

# print(random.choice(["яблоко", "банан", "груша"])) # случайный выбор из списка

# letters = "qwertyuiopasdfghjklzxcvbnm" 

# print(random.choice(letters))

# random

# print(random.choice("qwertyuiopasdfghjklzxcvbnm"))




import os
os.name


# print(os.name)           
# print(os.getcwd())       
# os.mkdir("new_folder2")  
# os.remove("main.py")  

# macOS
# os.system('sudo shutdown -r now')
# os.system('nano main2.py')

# Windows
# os.system('shutdown /s /t 15')
# os.system('mkdir os_2')
# os.system('nano main2.py')

print(os.listdir())
# Работает с файлами и папками, удобно в проектах.




# Что такое POSIX?

# POSIX — это стандарт для операционных систем (Unix-like систем).

# К таким системам относятся:
# MacOS 
# Linux 


# Возможные значения os.name
# posix   # MacOS, Linux
# nt      # Windows





# Пример
# import os


# TASKS

#random
# 1. Сгенерировать пароль длиной 8 символов (буквы и цифры).


# passwdord = ""
# letters = "qwertyuiopasdfghjklzxcvbnm"

# import random

# for i in range(8):
#     if i % 2 == 1:
#         passwdord += random.choice(letters)
#     else:
#         passwdord += str(random.randint(1, 9))

# print(passwdord)




# OS
# 2. Вывести список всех directorii в текущей папке.

l = os.listdir()

for dir in l:
    print(dir)

# 3. Ты на Mac или Linux / Ты на Windows




# if os.name == "posix":
#     print("Ты на Mac или Linux")
# elif os.name == "nt":
#     print("Ты на Windows")