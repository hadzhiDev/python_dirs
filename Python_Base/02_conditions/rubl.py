n = int(input('Enter the number of rubls from 0 to 999: '))

def compare(n2):
    n2 = n % 10
    if n2 == 1 :
        print(n, 'рубль')
    elif n2 >= 2 and n2 <= 4 :
        print(n, 'рубля')
    else :
        print(n, 'рублей')

if n >= 11 and n <= 14 or (n % 100) >= 11 and (n % 100) <= 14 :
    print(n, 'рублей')
elif n > 100 :
    n2 = n % 100 
    compare(n2)
else :
    compare(n)
    