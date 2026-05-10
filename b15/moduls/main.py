# Что такое модуль?
# Модуль — это просто набор функций и классов, собранных в отдельном файле.
# В Python их можно:
# использовать встроенные (os, random, math, json и т.д.)
# создавать свои

# модули нужны Чтобы не писать всё с нуля. 
# Например, чтобы не придумывать как вычислить квадратный корень — можно использовать math.sqrt().




# math (математика). 
import math

# print(math.sqrt(16))   # 4.0
# print(math.pow(2, 4),)  # 16.0
# print(1.5 * math.pi)         # 3.14159...
# print(math.factorial(5)) # 120

# Используется для математики, геометрии, алгоритмов.




# random (случайные числа)
import random

# print(random.randint(1, 999999))
# print(random.choice(["яблоко", "банан", "груша"])) # случайный выбор из списка

# random

# print(random.choice("qwertyuiopasdfghjklzxcvbnm"))



# os
import os

# print(os.name)           
# print(os.getcwd())       
# os.mkdir("new_folder2")   
# os.remove("file.txt")  

# macOS
# os.system('sudo shutdown -r now')

# Windows
# os.system('shutdown /s /t 15')
# os.system('mkdir os_2')
# os.system('nano main2.py')

# os.listdir()
# Работает с файлами и папками, удобно в проектах.


# Math
# Найти площадь круга радиусом r (пусть вводят с клавиатуры).
# Посчитать факториал введённого числа.

# Random
# Сделать программу «угадай число» (компьютер загадывает число, пользователь вводит).

import random
num = random.randint(1, 9)

while True:
    user_res = int(input("угадай число: "))

    if user_res == num:
        print("pravilno")
        break


#random
# 1. Сгенерировать пароль длиной 8 символов (буквы и цифры).

# OS
# 2. Вывести список всех файлов в текущей папке.
# 3. Написать программу, которая создаёт папку test, а потом удаляет её.