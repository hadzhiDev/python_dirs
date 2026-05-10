class Person():

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def say_hi(self):
        print(f'{self.name} said hello')

    def __str__(self):
        return f'{self.name} - {self.age}'


class Worker:

    def __init__(self, experience, salary):
        self.experience = experience
        self.salary = salary

    def say_experience(self):
        print(f'My experience is {self.experience} years')
        return self.experience

    def say_hi(self):
        print(f'said hello 2')
    

class Doctor(Person, Worker):
    
    def __init__(self, name, age, experience, salary, majoring):
        super().__init__(name, age)
        Worker.__init__(self, experience, salary)
        self.majoring = majoring

    def say_hi(self):
        super().say_hi()
        Worker.say_hi(self) 
        print('Hey!')

    def say_experience(self):
        prev_exp = super().say_experience()
        print(f'My experience is {prev_exp + 2} years')
        return prev_exp

hoji = Doctor('Hojiacbar', 20, 10, 50000, 'bone searcher')

hoji.say_hi()
Worker.say_hi(hoji)

hoji.say_experience()
