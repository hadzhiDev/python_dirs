# Создайте класс Student.

# У класса должны быть атрибуты:
# - name (имя)
# - last_name (фамилия)
# - phone (номер телефона)

# Затем создайте несколько объектов (экземпляров) этого класса.

# Для каждого объекта передайте разные данные (имя, фамилия, телефон).

# После этого выведите данные каждого студента.








# Задача
# Сделать класс BankAccount:
# атрибуты: owner, balance (по умолчанию = 0)
# методы: deposit(amount), withdraw(amount), get_balance()


class BankAccount:
    def __init__(self, owner: str, balance: float=0):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        print(f"Баланс для {self.owner}: {self.balance}")

    def deposit(self, amount):
        self.balance += amount


account1 = BankAccount("Amin", 70.23)
print(account1.owner)
print(account1.__balance)
account1.get_balance()
account1.deposit(120)
account1.get_balance()


account2 = BankAccount("Muaz", 300)
account2.get_balance()
    