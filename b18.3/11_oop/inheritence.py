# В объектно-ориентированном программировании (ООП) термин «расширение» 
# в первую очередь относится к концепции наследования, 
# при которой новый класс (дочерний или подкласс) создаётся на основе существующего класса 
# (родительского или суперкласса)

# Базовый класс — это шаблон.
# Дочерний класс — наследует всё от базового, но может добавлять новые атрибуты/методы или переопределять старые.
# Используется ключевое слово class Child(Parent):.



class Person:
    def __init__(self, name: str, last_name: str, age: int):
        self.name = name
        self.last_name = last_name
        self.age = age


class Student(Person):
    def __init__(self, name: str, last_name: str, age: int,  course: str, group:str, contract: int):
        super().__init__(name, last_name, age)
        self.course = course
        self.group = group
        self.contract = contract
    
    def study(self):
        print(f"{self.name} учится на курсе {self.course} в группе {self.group} с контрактом {self.contract}")


# student1 = Student("Ali", "Iretov", 14, "Back-End", "b18.3", 8000)

# print(student1.name)
# print(student1.last_name)
# print(student1.course)

# class Mentor(Person):
#     def __init__(self, name, last_name, age, experience: float, salary):
#         super().__init__(name, last_name, age)
#         self.experience = experience
#         self.salary = salary

# mentor1 = Mentor("Asadbek", "Kasymov", 22, 1.5, 40000)

# print(mentor1.name)
# print(mentor1.last_name)
# print(mentor1.age)
# print(mentor1.salary)




class Vehicle:
    def __init__(self, name, brand, speed):
        self.name = name
        self.brand = brand
        self.speed = speed

    def drive(self):
        print(f"{self.name}-{self.brand} едет со скоростью {self.speed} км/ч")


class Car(Vehicle):
    def __init__(self, name, brand, speed, engine):
        self.engine = engine
        super().__init__(name, brand, speed)

    def drive(self):
        print(f"Машина {self.name}-{self.brand} едет со скоростью {self.speed} км/ч")


car1 = Car("Camry 80", "Toyota", 280, 524)

car1.drive()


class Bicycle(Vehicle):
    def __init__(self, name, brand, speed, chain):
        self.chain = chain
        super().__init__(name, brand, speed)

    def drive(self):
        print(f"Велосипед {self.name}-{self.brand} едет со скоростью {self.speed} км/ч")



    
