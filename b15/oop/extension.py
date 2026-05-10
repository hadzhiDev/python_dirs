# В объектно-ориентированном программировании (ООП) термин «расширение» 
# в первую очередь относится к концепции наследования, 
# при которой новый класс (дочерний или подкласс) создаётся на основе существующего класса 
# (родительского или суперкласса)

# Базовый класс — это шаблон.
# Дочерний класс — наследует всё от базового, но может добавлять новые атрибуты/методы или переопределять старые.
# Используется ключевое слово class Child(Parent):.


# class Vehicle:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.speed = speed

#     def drive(self):
#         print(f"{self.brand} едет со скоростью {self.speed} км/ч")


# t = Vehicle("BMW", 360)
# transport2 = Vehicle("Lespo", 50)

# class Car(Vehicle):
#     def drive(self):
#         print(f"Машина {self.brand} едет со скоростью {self.speed} км/ч")


# class Bike(Vehicle):
#     # def drive(self):
#     #     print(f"Велосипед {self.brand} едет со скоростью {self.speed} км/ч")
#     pass

# c = Car("BMW", 180)
# b = Bike("Trek", 40)

# # t.drive()
# # c.drive()
# b.drive()




class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("Недостаточно средств")


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest=0.05):
        # self.owner = owner
        # self.balance = balance
        super().__init__(owner, balance)
        self.interest = interest

    def add_interest(self):
        self.balance += self.balance * self.interest


# acc = SavingsAccount("Hoji", 1000)
# acc.add_interest()
# print(acc.balance)  # 1050




# Сделать базовый класс Person (name, age).
# Создать дочерние классы Student и Teacher с разными методами (study, teach).

# Сделать базовый класс Shape (фигура).
# От него унаследовать Rectangle и Circle, добавить методы для подсчёта площади.

# Сделать класс Employee (имя, зарплата).
# От него унаследовать Manager, добавить метод add_bonus().




try:
    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age

        # last_name = "ghwdfjc"


    class Child(Person):
        def study(self):
            print(f" {self.name} учится.")

        # last_name = "wdcedced2"


    class Student(Child):
        # last_name = "Muhammad"
        pass


    stdudent1 = Student("hoji", 21)


    print(stdudent1.last_name)
except Exception:
    print("нет такого атрибута")