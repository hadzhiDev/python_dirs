# def age(x):
#     return x**2 
# z = age(2)

# print(z)

print('---------')
# a = lambda x: x**2

# print(a(2))

# def hojja(x, y):
#     return x+y

# d = hojja(54, 15)
# print(d)

# s = lambda x, y: x+y
# print(s(3, 3))

# result = lambda x: 'schetnoe' if x % 2 == 0 else 'ne schetnoe'
# print(result(13))
# def odd(x) :
#     if x % 2 == 0 :
#         print(x, 'is even')
#     else :
#         print(x, 'is odd')
# odd(13)

def my_map(my_func, my_iter) :
    result = []
    for item in my_iter :
        new_item = my_func(item)
        result.append(new_item)
    return(result)

nums = [3, 4, 5, 6, 7]

cubs = my_map(lambda x: x**3, nums)

# print(cubs)

# print(max(5, 8, 12))

maps = [3, 4, 5, 6, 7]
print(list(map(lambda x: x**2, maps)))