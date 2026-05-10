# Что такое OOP?
# Это способ писать код, где мы думаем не про функции и данные отдельно, а про объекты (как в реальной жизни).

# Проще говоря, мы берем предмет из реального мира, описываем его шаблоном (чертежом), 
# а потом создаем конкретные экземпляры этого предмета.

# Основные термины

# Класс → шаблон, чертёж.
# Объект → конкретный экземпляр класса.
# Методы → функции внутри класса.
# Атрибуты → переменные внутри класса.

# def show_name(name="Hoji"):
#     print(name)

# show_name()


# class Car:
#     def __init__(self, brand, model, price, color):
#         self.brand = brand
#         self.model = model
#         self.price = price
#         self.color = color

#     def drive(self):
#         print(f"{self.brand} {self.model} едет!")
    
#     def show_price(self):
#         print(f"Цена {self.brand} {self.model} - {self.price}$")

# car1 = Car("BMW", "X5", 20, 50000, "black", 20)
# # car2 = Car("Audi", "A6")

# car1.drive(50)   # BMW X5 едет!
# car1.show_price()
# car2.drive()  # Audi A6 едет!

# Задача
# Сделать класс BankAccount:
# атрибуты: owner, balance (по умолчанию = 0)
# методы: deposit(amount), withdraw(amount), get_balance()


# class BankAccount:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount

#     def withdraw(self, amount):
#         self.balance -= amount
    
#     def get_balance(self):
#         print(self.balance)

# account1 = BankAccount("Hoji", 1000)
# account1.deposit(500)
# account1.get_balance()
# account1.withdraw(700)
# account1.get_balance()


# class car
        
class Person:
    # name = "Hoji"
    # age = 20
    pass

person1 = Person()
person1.name = "Hoji2" 
person1.age = 22

print(person1.name)  # Hoji2
print(person1.age)   # 22


# Зачем нужен __init__?

# Без __init__:
# атрибуты мы задаём вручную после создания объекта или прописываем "жёстко" в классе.
# С __init__:
# мы можем сразу при создании объекта задавать значения.


# Принципы OOP

# 1. Инкапсуляция → прячем детали реализации.
# (пример: у машины есть двигатель, но мы его не видим, просто жмём газ).

# 2. Наследование → класс может наследовать другой. / создаём новый класс на основе существующего. 

# ex:
# class ElectricCar(Car):
#     def charge(self):
#         print(f"{self.brand} {self.model} заряжается!")


# 3. Полиморфизм → возможность использовать один интерфейс для разных типов объектов.

# ex:
# class Dog:
#     def sound(self): return "Гав!"

# class Cat:
#     def sound(self): return "Мяу!"

# pets = [Dog(), Cat()]
# for pet in pets:
#     print(pet.sound())  # Гав! Мяу!




# Создать класс User с атрибутами: name, email.
# Сделать метод say_hello(), который выводит: "Привет, я {name}".


# Класс Rectangle
# Создай класс Rectangle с атрибутами: width, height.
# Добавь методы:
# area() — возвращает площадь,
# perimeter() — возвращает периметр.



# Класс Book
# Создай класс Book с атрибутами: title, author, year.
# Добавь метод get_info(), который выводит строку:
"Книга: {title}, Автор: {author}, Год: {year}"