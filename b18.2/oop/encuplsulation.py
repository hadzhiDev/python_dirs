"""   Инкапсуляция   """
# Инкапсуляция — ограничение доступа к составляющим объект компонентам (методам и переменным). 
# Инкапсуляция делает некоторые из компонент доступными только внутри класса.

# Инкапсуляция — это скрытие данных внутри класса.
# В Python это делают так:

# Обычный атрибут: self.name → доступен везде
# Защищённый: self._salary → «не трогай, но можно»
# Приватный: self.__password → недоступен напрямую снаружи


class User:
    def __init__(self, name, password):
        self.name = name            # публичное public
        self._balance = 0           # защищённое protected
        self.__password = password  # приватное private

    def check_password(self, pwd):
        if pwd == self.__password:
            print("vash parol: ", self.__show_password())
        else:
            print("nevernyi parol") 
    
    def __show_password(self):
        return self.__password


user1 = User("Hojiakbar", "hoji2003")
user1.check_password("hoji2003")

# print(user1.name)
# print(user1.__password)

# user1.__show_password()
# user1.check_password("hoji2001")



# tasks

class Person:
    pass
# __name

# get_name
# set_name(new_name)

person1 = Person("Hoji")
person1.__name




# Task

# Условие

# Есть разные способы оплаты, но один интерфейс.

# Базовый класс

# Создай класс PaymentMethod:
# метод pay(amount)=
# ничего не делает, только заготовка (заглушка)

class PaymentMethod:
    def pay(self, amount):
        pass


# Дочерние классы
class CashPayment:
    pass

# pay(amount) → выводит

# Оплата наличными: <amount>
class CardPayment:
    pass

# имеет атрибут balance

# pay(amount):
# если хватает денег → уменьшает баланс
# иначе → "Недостаточно средств на карте"

class CryptoPayment:
    pass

# pay(amount) → выводит

# Оплата криптовалютой: <amount>
# Главная часть (ВАЖНО)

# Создай список разных способов оплаты:

payments = [
    CashPayment(),
    CardPayment(1000),
    CryptoPayment()
]

# Пройди по списку одним циклом и вызови pay(300)
# НЕ использовать if isinstance 