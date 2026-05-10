code = input('Enter code to access functions: ')

def code_verificator(func):
    def inner_func(*args, **kwags):
        if code == '1111':
            return func(*args, **kwags)
        print('Code is incorrect') 
    return inner_func


@code_verificator
def sum(*args):
    s = 0
    for i in args:
        s += i
    print(s)


# @code_verificator
# def fac(*args):
#     s = 1
#     for i in args:
#         s *= i
#     print(s)

# fac(1, 3)
sum(2, 5, 4, 4, 4, k=4, a=5)