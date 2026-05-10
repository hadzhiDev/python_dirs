# ООП в Python — это парадигма программирования, основанная на использовании классов (шаблонов) и 
# объектов (экземпляров) для организации кода, объединяющая данные (атрибуты) и поведение (методы) 
# в логические компоненты. Основные принципы — наследование, инкапсуляция и полиморфизм, позволяющие 
# создавать масштабируемые и читаемые приложения.



# Что такое OOP?
# Это способ писать код, где мы думаем не про функции и данные отдельно, 
# а про объекты (как в реальной жизни).

# Проще говоря, мы берем предмет из реального мира, описываем его шаблоном (чертежом), 
# а потом создаем конкретные экземпляры этого предмета.

# Основные термины

# Класс → шаблон, чертёж.
# Объект → конкретный экземпляр класса.
# Методы → функции внутри класса.
# Атрибуты → переменные внутри класса.

# __init__ — это специальный метод, который вызывается при создании объекта.


# class News:
#     def __init__(self, id, title, description, content=""):
#         self.id = id
#         self.title = title
#         self.description = description
#         self.content = content


from datetime import datetime

today = datetime.now().date()

class Ad:
    def __init__(
        self, title, user_name, 
        price, phone_number, description=None, address='', date=today, view_count=0,
    ):
        self.title = title
        self.description = description
        self.user_name = user_name
        self.price = price
        self.address = address
        self.view_count = view_count
        self.date = date
        self.phone_number = phone_number
        
ad1 = Ad(
    title = "Требуются сотрудники во ВкусВилл",
    # description = "Открыты вакансии: • Сборщик заказов • Кассир • Продавец • Грузчик 💰 Оплата — 250 ₽ в час 📅 Выплаты еженедельно ",
    user_name = "Адилет",
    phone_number = "+79774008408",
    price=11200.00,
)
print(ad1.title)
print(ad1.view_count)
print(ad1.date)
print(ad1.address)
print(ad1.description)
        



class Car:
    def __init__(self, name, color, mark):
        self.name = name
        self.color = color
        self.mark = mark

car1 = Car("matiz", "red", "daewoo")

# print(car1.name)
# print(car1.color)
# print(car1.mark)



car2 = Car("avante", 'white', 'hyundai')

# print(car2.name)
# print(car2.color)
# print(car2.mark)




# Задача
# Сделать класс BankAccount:
# атрибуты: owner, balance (по умолчанию = 0)
# методы: deposit(amount), withdraw(amount), get_balance()


# class BankAccount:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
    
#     def get_balance(self):
#         print(f"{self.owner}'s balance: {self.balance}")
    
#     def deposit(self, amount):
#         self.balance += amount


# account1 = BankAccount(owner="Hojiakbar", balance=1000)
# account2 = BankAccount(owner="Begijan", balance=2000)

# account1.get_balance()
# account1.deposit(500)
# account1.get_balance()


# account2.get_balance()
# account2.deposit(1000)
# account2.get_balance()


# print(account.owner)
# print(account.balance)

# account.get_balance() # Метод get_balance используется для получения текущего баланса счета.
# account.deposit(500) # Метод deposit используется для пополнения счета.
# account.withdraw(200) # Метод withdraw используется для снятия средств со счета.

    