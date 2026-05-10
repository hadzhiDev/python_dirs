import json

class User():

    def __init__(self, username, fullname, email, age, phone, password) -> None:
        self.username = username
        self.fullname = fullname
        self.email = email
        self.age = age
        self.phone = phone
        self.__password = password


    def register(self):
        
        new_user = [
            self.username,
            self.fullname,
            self.email,
            self.age,
            self.phone,
            self.__password,
        ]
        return new_user
    def addUser(self):
        with open(
            '/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/19_OOP/OOP_crud/users.json', 
            'r+'
        ) as file:
            new_user = self.register()
            data = json.loads(file.read())
            data.append(new_user)
            file.seek(0)
            json.dump(data, file, indent = 4)
            print(data)


username_in = input('Enter you username: ')
fullname_in = input('Enter you fullname: ')
email_in = input('Enter you email: ')
age_in = int(input('Enter you age: '))
phone_in = int(input('Enter you phone: '))
password_in = input('Enter you password: ')

user = User(username_in, fullname_in, email_in, age_in, phone_in, password_in)
user.addUser()