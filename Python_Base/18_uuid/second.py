from uuid import uuid4

name = "Belek"
password = "qwerty"

users = []
 
while True:
    choice = int(input("Choose one option: \n1) register\n2) read list of users\n"))
    if choice == 1:
        new_name = input("Entaer your name: ")
        new_password = input("Enter your pasword: ")
        new_user = {
           "name": new_name,
            "password": new_password,
            "uuid": str(uuid4()),
        }
        users.append(new_user)
    elif choice == 2:
        admin_name = input("Entaer admin's name: ")
        admin_password = input("Enter admin's pasword: ")
        if admin_name == name and admin_password == password:
            users_info = ''
            for item in users:
                users_info += f"""
    name: {item["name"]}
    password: {item["password"]}
    uuid_key: {item["uuid"]}
"""
            print(users_info if users_info else 'no user has been registered yet')
        elif admin_name != name and admin_password != password:
            print('Sorry, only admin can see list of users')
                

