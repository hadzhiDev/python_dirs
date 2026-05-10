n1 = int(input('Введите первую цифру: '))
n2 = int(input('Введите второе число: '))

size = int(input('Введите размер квадрата: '))

def square(x, triangle, size):
    res = '\n'
    count = 1

    for i in range(size):
        for j in range(size):
            if j == count -1 or j == 10 - count:
                res += f'{x} '
            else:
                res += f'{triangle} '
        res += f'\n'
        count += 1

    return res
    
final_result = square(n1, n2, size)

print(final_result)