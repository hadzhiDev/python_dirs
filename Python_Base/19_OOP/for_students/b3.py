# class Student:
#
#     def __init__(self, name, age, group):
#         self.name = name
#         self.age = age
#         self.group = group
#
#     def __str__(self):
#         return f'{self.name} - {self.age}'
#
#     def get_student_info(self):
#         print(f'''
#     name: {self.name}
#     age: {self.age}
#     group: {self.group}
#         ''')
#
#
# person = Student('Nursultan',15, 'b3')
# person2 = Student('Hojiakbar',20, 'b2')
#
# # person.get_student_info()
#
# print(person)


class Greeting:

    def __init__(self, name1, name2):
        self.name1 = name1
        self.name2 = name2

    def say_hello(self):
        print(f'{self.name1} said hello to {self.name2}')


first_greeting = Greeting('Oroz', 'Bakhrom')
first_greeting.say_hello()