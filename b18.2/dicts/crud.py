users = [
    {"name": "Hoji", "age": 22},
    {"name": "Tillo", "age": 28},
]

# for i, user in enumerate(users):
#     print(i + 1, user)


while True:
    action = int(input("""
Select action:
1) Add User
2) Read 
3) Update
4) Delete
5) Exit  
"""))
    
    if action == 1:
        new_name = input("Enter user's name: ")
        new_age = int(input("Enter user's age: "))
        new_user = {
            "name": new_name,
            "age": new_age,
        }
        users.append(new_user)
        print("New user was added succassfully !")

    elif action == 2:
        for i, user in enumerate(users):
            print(i + 1, user["name"], user['age'])
    
    elif action == 3:
        for i, user in enumerate(users):
            print(i + 1, user["name"], user['age'])

        
        num_of_user = int(input("Select the user to change"))

        new_name = input("Enter new name: ")
        new_age = input("Enter new age: ")

        users[num_of_user - 1]["name"] = new_name
        users[num_of_user - 1]["age"] = new_age
    
    elif action == 5:
        print("You exited our system: ")
        break