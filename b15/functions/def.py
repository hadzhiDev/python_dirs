# def say_hello():
#     pass 


# def say_hello():
#     print("Hello, world !")
#     nums = [121, 34, 354, 45]
#     # for num in nums:
#     #     print(num)
#     return nums
    

# # ress = say_hello()
# # print(type(ress))

# ans = input("Enter something: ")

# if ans != "":
#     l = say_hello()
#     print(l)


# def func_with_params(name, age, email):
#     print(name)
#     print(age)
#     print(email)


# func_with_params("Hoji", 21, "hadzhi@gnmail.com")
# func_with_params("Begijon", 20, "begijan@gnmail.com")




# def check_password(password):
    
#     if len(password) >= 8 and not password.isdigit() and not password.isalpha():
#         print("пароль надежный")
#     else:
#         print("пароль слабый")


# check_password("password0513")




# def say_hello(name):
#     # print(f"hello, {name}")
#     return f"hello, {name}"

# res = say_hello("Hoji") + " jhwdgckude"
# print(res)





def newfunc(n):
    def myfunc(x):
        return x + n
    return myfunc


new = newfunc(100)
new1 = new(2)
print(new1) 