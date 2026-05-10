p = int(input('Enter p: '))

prevResult = 10
sum = 0
i = 1

while sum < 200:
    prevResult = prevResult + (prevResult * p / 100)
    sum += prevResult
    i += 1

print(f'{i} дней, {sum} км')

        
        