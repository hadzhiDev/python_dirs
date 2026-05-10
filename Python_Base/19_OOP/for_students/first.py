# class Tiles:
#
#     def __init__(self, brand, size_h, size_w, price):
#         self.brand = brand
#         self.size_h = size_h
#         self.size_w = size_w
#         self.price = price
#
#     def get_data(self):
#         print(f'''  b
#         Brand: {self.brand},
#         Height: {self.size_h},
#         Width: {self.size_w},
#         Price: {self.price},
#         ''')
#
#
# brand = input('brand: ')
# height = int(input('height: '))
# width = input('width: ')
# price = input('price: ')
#
#
# tiles = Tiles(brand, height, width, price)
# # tiles.get_data()


class Student:

    def __init__(self, first_name, last_name, group, average_mark):
        self.first_name = first_name
        self.last_name = last_name
        self.group = group
        self.average_mark = average_mark

    def get_average_mark(self):
        if self.average_mark >= 5:
            return 2000
        else:
            return 1900

    def get_student_info(self):
        print(f'''
        Name: {self.first_name},
        Surname: {self.last_name},
        group: {self.group},
        average_mark: {self.get_average_mark()},
        ''')


student = Student('Asadbek', 'Avazov', 'b7', 4.5)
student.get_student_info()

student2 = Student('Aiperi', 'Meimanbekova', 'b7', 5)
student2.get_student_info()











