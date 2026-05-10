# Задание 1 — Класс Phone

# Создайте класс Phone.

# Атрибуты:
# модель
# заряд батареи

# Методы:
# call() — уменьшает заряд на 10
# charge() — заряжает телефон до 100





# 2 Класс Student:

# приватные атрибуты:
# __name
# __grades = []

# методы:
# add_grade(grade) — добавляет оценку 0–100
# average() — возвращает среднее значение

# нельзя добавить неправильную оценку (например 150)


class Student:
    def __init__(self, name, grades):
        self.__name = name
        self.__grades = grades

    def average(self):
        return sum(self.__grades) / len(self.__grades)
    
    def add_grade(self, grade):
        self.__grades.append(grade)


student1 = Student("Shoxjahon", [50, 70, 85, 90, 65])

print(student1.average())
student1.add_grade(90)
print(student1.average())

# print(student1.__name)
# print(student1.__grades)