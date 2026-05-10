# В объектно-ориентированном программировании (ООП) термин «расширение» 
# в первую очередь относится к концепции наследования, 
# при которой новый класс (дочерний или подкласс) создаётся на основе существующего класса 
# (родительского или суперкласса)

# Базовый класс — это шаблон.
# Дочерний класс — наследует всё от базового, но может добавлять новые атрибуты/методы или переопределять старые.
# Используется ключевое слово class Child(Parent):.


# class Person:
#     def __init__(self, name, last_name, age):
#         self.name = name
#         self.last_name = last_name
#         self.age = age


# class Student(Person):
#     def __init__(self, name, last_name, age, course, group, contract=8000):
#         self.course = course
#         self.group = group
#         self.contract = contract
#         super().__init__(name, last_name, age)


# class Mentor(Person):
#     def __init__(self, name, last_name, age, salary, experience):
#         self.salary = salary
#         self.experience = experience
#         super().__init__(name, last_name, age)
        

# student1 = Student("Alihan", "Zaripov", 14, "Back-End", "b18.2")
# student2 = Student("Umar", "Sadykzhanov", 16, "Back-End", "b18.2")

# print(student1.name)
# print(student2.name)




# class Vehicle:
#     def __init__(self, name, brand, speed):
#         self.name = name
#         self.brand = brand
#         self.speed = speed

#     def drive(self):
#         print(f"{self.name}-{self.brand} едет со скоростью {self.speed} км/ч")


# class Car(Vehicle):
#     def __init__(self, name, brand, speed, engine):
#         self.engine = engine
#         super().__init__(name, brand, speed)

#     def drive(self):
#         print(f"Машина {self.name}-{self.brand} едет со скоростью {self.speed} км/ч")


# class Bicycle(Vehicle):
#     def __init__(self, name, brand, speed, chain):
#         self.chain = chain
#         super().__init__(name, brand, speed)
    def ...

    


# car1 = Car("Sanata", "Hyundai", 260, "4v")

# car1.drive()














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






# Переопределение + дополнительная логика

# Базовый:

# class BankAccount:
#     def withdraw(amount)

# Дочерний:

# class PremiumAccount(BankAccount)

#  • если баланс < 0 → разрешить только Premium
#  • добавить комиссию


class BankAccount:
    def __init__(self, owner: str, balance: float):
        self.owner = owner
        self.balance = balance
    
    def withdraw(self, amount):
        if self.balance > amount:
            self.balance -= amount
        else:
            print("Недостаточно средство !")
    
    def show_info(self):
        return f"""
Owner: {self.owner}
Balance: {self.balance}
"""
    

class PermiumAccount(BankAccount):
    def __init__(self, owner, balance):
        super().__init__(owner, balance)

    def withdraw(self, amount):
        comission = (amount * 1.5) / 100
        balance -= amount + comission


account1 = BankAccount("Hojiakbar", 2000.25)

print(account1.show_info())