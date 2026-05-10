# 1. Декоратор — это функция, которая улучшает другую функцию,
# не изменяя её код


def decorator(func):
    def wrapper(name):
        print("Do funktsii")
        func(name)
        print("posle funtsii")

    return wrapper

# def say_hello():
#     print("Hello World!")

def show_name(name):
    print(name)

# show_name("Hoji")

decorated = decorator(show_name)
decorated("Hoji")




# 2. Функция внутри функции (база)



# 3. Функция как аргумент



# 4. декоратор без @



# 5. С @