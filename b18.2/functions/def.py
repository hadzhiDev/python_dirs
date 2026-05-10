



# def say_hello():
#     print("Hello")


# say_hello()



# def greeting(name):
#     print(f"Hello, {name}")


# greeting("Hojiakbar")



# def user_info(name, age, is_student):
#     print(f"""
# Name: {name},
# age: {age},
# is_student: {is_student},
# """)
    

# user_info("Hojiakbar", 22, False)


pw = input("")

def check_password(password):
    """
    Условия проверки пароля

    Пароль считается корректным, если:
    1. Длина пароля не меньше 8 символов
    2. Пароль содержит хотя бы одну цифру
    """
    includes_number = False
    for i in password:
        if i.isdigit():
            includes_number = True
    
    if len(password) >= 8 and includes_number:
        return "password is correct"
    return "password is weak"
    


print(check_password(pw))
