num = int(input('Enter a number: '))
s = 1

while num > 1:
    s = s * num
    num -= 1
    print(s)
print(s)