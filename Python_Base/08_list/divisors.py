num = int(input('Enter the numbar: '))

def divisors(n):
    # arr = []
    # for i in range(1, n):
    #     if n % i == 0:
    #         arr.append(i)
    return list(i for i in range(1, n) if n % i == 0)

print(divisors(num))

strr = 'abcd'

print(strr.endswith('c'))
