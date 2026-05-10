"""   Инкапсуляция   """
# Инкапсуляция — ограничение доступа к составляющим объект компонентам (методам и переменным). 
# Инкапсуляция делает некоторые из компонент доступными только внутри класса.

# Инкапсуляция — это скрытие данных внутри класса.
# В Python это делают так:

# Обычный атрибут: self.name → доступен везде
# Защищённый: self._salary → «не трогай, но можно»
# Приватный: self.__password → недоступен напрямую снаружи


class User:
    def __init__(self, name, balance, password):
        self.name = name            # публичное public
        self._balance = balance           # защищённое protected
        self.__password = password  # приватное private

    def check_password(self, pwd):
        if pwd == self.__password:
            print("vash parol: ", self.__show_password())
        else:
            print("nevernyi parol") 
    
    def __show_password(self):
        return self.__password
    

# user1 = User("Mustafa", 2088.37, "mustafa2013")
# # print(user1.__password)
# # print(user1.__show_password())
# user1.check_password("mustafa2013")




# tasks

# class Person:
#     pass
# __name

# get_name
# set_name(new_name)

# person1 = Person("Hoji")
# person1.__name


class Person:
    def __init__(self, name):
        self.__name = name
    
    def get_name(self):
        print(f"Vashe imya: {self.__name}")

    def set_name(self, new_name):
        self.__name = new_name


# person1 = Person("Busora")
# person1.get_name()
# person1.set_name("Busya")
# person1.get_name()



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
