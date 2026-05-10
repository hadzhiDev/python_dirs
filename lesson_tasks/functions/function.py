def sum(a, b):
    return a + b, type(a + b)

res, typeOfRes = sum(b = input(), a = input()) # 4
res, typeOfRes = sum(1, 3) # 4
print(res, typeOfRes)


def advancedSum(a, b, *args, **kwargs):
    print(a, b, args, kwargs['name'], kwargs)
    return None

hoji = {'name': 'Hojikbar', 'age': 20}

advancedSum(1, 3, 5, 324, 4234, c = 23, name2 = '23', **hoji)