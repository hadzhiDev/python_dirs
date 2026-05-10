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
        self.__show_password()
        return pwd == self.__password
    
    def __show_password(self):
        print(self.__password)



u = User("Hoji", "1234")
# print(u.name)         # OK
# print(u._balance)     # можно, но не рекомендуется
# print(u.__password)   # ошибка

print(u.check_password("12342342"))
# print(u.__show_password())
