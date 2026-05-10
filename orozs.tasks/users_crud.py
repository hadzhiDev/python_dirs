users = [
    {
        'name': 'Hadzhi',
        'age': 20,
        'profession': 'full-stack'
    },
    {
        'name': 'Nurullo',
        'age': 20,
        'profession': 'tester'
    },
    {
        'name': 'Jasur',
        'age': 21,
        'profession': 'front-end'
    },
    {
        'name': 'Abdul Majid',
        'age': 18,
        'profession': 'front-end'
    },
]

def user_info(arr):
    lis = ''
    for i, user in enumerate(arr):
        lis += f"{i+1}) Name: {user['name']}, Age: {user['age']}, Profession: {user['profession']}\n"
    return lis

def delete_user(user):
    pass

print('Welcome to crud system !')

while True:
    option = int(input('Choose an option:\n1) List of users\n2) Update user\n'))
    if option == 1:
        pass
    elif option == 2: print(user_info(users))
    elif option == 3:
        which_user = int(input(user_info(users)))-1
    elif option == 4:
        del_user = int(input(user_info(users)))-1
        delete_user(users[del_user], )