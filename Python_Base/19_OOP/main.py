class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def say_hi(self):
        print(f'{self.name} said hello')

    def __str__(self):
        return f'{self.name} - {self.age}'


oroz = Person('Oroz', 20)
oroz.say_hi()

# print(oroz.__dict__) 
# print(oroz.__dir__())
print(oroz)

# dictt = oroz.__dict__
# empty_str = f"{dictt['name']} - {dictt['age']}"
# print(empty_str)

# hoji = oroz.__class__('Hoji', 20)
# hoji.say_hi()

# hoJI = Person('Hojiakbar', 20)
# hoJI.say_hi()
# print(hoJI)