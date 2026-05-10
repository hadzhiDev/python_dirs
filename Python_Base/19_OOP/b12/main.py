class Employee:
    fio = None
    age = 0

    def __init__(self, fio):
        self.fio = fio
        self.age = 25

    def show(self):
        print(self.fio)
        print(self.age)
    

pult = Employee("ddd")
second = Employee("eee")
pult.show()
second.show()
