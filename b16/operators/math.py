

# num = 10


# print(num / 4) # 2.5
# print(num // 4) # 2
# print(num % 4, 10 % 3) # 2 1
# print(num ** 3) # 1000

# num = 10
# num2 = 2
# operator = input()

# # print(operator)

# if operator == "-":
#     print(num - num2)


# num = 10

# print(num % 2 == 0)


n = int(input("Enter number: "))

# print(n % 2 == 0, n % 3 == 0)

if n % 2 == 0 and n % 3 == 0:
    print("Делится на 2 и 3")
elif n % 2 == 0 and not n % 3 == 0:
    print("Делится на 2")
elif not n % 2 == 0 and n % 3 == 0:
    print("Делится на 3")
else:
    print("Не делится ни на 2, ни на 3")

