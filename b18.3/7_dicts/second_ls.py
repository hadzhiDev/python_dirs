users = [
    {
        "username": "moidinova",
        "email": "hadicha@gmail.com"
    },
    {
        "username": "umaroff",
        "email": "umar@gmai.com",
    },
    {
        "username": "hadzhi17",
        "email": "hm03.business@gmai.com",
    }
]

username = "hadzhi17"
found_user = None

for user in users:
    if user["username"] == username:
        found_user = user

# print(found_user)

users.remove(found_user)
print(users)


# username = input("vvedite svoy nikneym: ")
# email = input("vvedite svoy email: ")

# new_user = {
#     "username": username,
#     "email": email
# }

# users.append(new_user)

# print(users[3])

# print(users[0]["email"])


# user = {
#     "username": "hadzhi17",
#     "email": "hm03.business@gmai.com",
# }

# print(user["email"])


