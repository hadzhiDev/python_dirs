def main_func(name): # or def main_func(value):
    # name = value
    def inner_func():
        print('Hello my friend', name)
    return inner_func

a = main_func('Hojiakbar')
# a()

def main(value):

    def inner(inner_value):
        print(value + inner_value)
    return inner

b = main(10)
# b(5)

def counter():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return print(count)
    return inner
c = counter()
# c()
# c()
r = counter()
# r()

# def avarageNums():
#     nums = []
#     def inner(num):
#         nums.append(num)
#         print(nums)
#         return print(sum(nums) / len(nums))
#     return inner

def avarageNums():  
    summ = 0 
    count = 0  
    def inner(num):
        nonlocal summ
        nonlocal count
        summ = summ + num
        count += 1
        return print(summ / count)
    return inner
d = avarageNums()
# d(10)
# d(20)

from datetime import datetime

def timer():
    start = datetime.now()
    def inner2():

        return datetime.now() - start
    
    return inner2
f = timer()
# print(f())

def mult(a, b, c):
    return print(a*b*c)
mult(10, 2, 2)

def multEr(func):
    count = 0
    def inner(*args, **kwargs):
        nonlocal count
        count +=1
        print(f"The function {func.__name__} called {count} times")
        return func(*args,**kwargs)
    return inner
m = multEr(mult)
m(12, 2, 4)