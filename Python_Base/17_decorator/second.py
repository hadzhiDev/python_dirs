from functools import wraps
import antigravity

def deco(func):
    def inner():
        print('start deco')
        func()
        print('end deco')
    return inner

@deco
def say():
    print('hello world')

d = deco(say)



# d()

def header(func):
    def inner(*args, **kwargs):
        print('<h1>')
        func(*args, **kwargs)
        print('</h1>')
    return inner

def table(func):

    @wraps(func)
    def inner(*args, **kwargs):
        print('<table>')
        func(*args, **kwargs)
        print('</table>')
    # inner.__name__ = func.__name__
    # inner.__doc__ = func.__doc__
    return inner

def say(name, surname, age):
    print('hello', name, surname, age)

a = table(header(say))
a('hojiakbar', 'Muhammad', 19)