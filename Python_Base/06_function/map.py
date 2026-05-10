import functools
letters = ['h', 'e', 'l', 'l', 'o']

result = functools.reduce(lambda x, y: x + y, letters)
print(result)

factorial = [1, 2, 3, 4, 5]
result = functools.reduce(lambda x, y: x * y, factorial)
print(result)