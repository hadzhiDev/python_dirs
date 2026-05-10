num = int(input('Enter the number: '))

def recursion(num, i, a, b, c):
    c = a + b
    a = b
    b = c
    i += 1
    if i >= num: return c
    print(c)
    return recursion(num, i, a, b, c)

# res = recursion(num, 2, 0, 1, 0)
print(recursion(num, 1, 0, 1, 0))