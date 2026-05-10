from uuid import uuid4

name = 'django'
password = 'qwerty'

users = []


while True:
    choice = int(input("Choose option: \n1) register \n2) read list of users\n"))
    if choice == 1:
        name = input("Enter your name: ")
        password = input('Enter your password: ')
        new_user = {
            "name": name,
            "password": password,
            "uuid_key": uuid4()
        }
        users.append(new_user)
    elif choice == 2:
        user_info = ''
        for item in users:
            user_info += f"""
    name: {item["name"]}
    password: {item["password"]}
    uuid_key: {item["uuid_key"]}
"""
        print(user_info if not user_info == '' else 'no user has been registered yet')


print(uuid4())