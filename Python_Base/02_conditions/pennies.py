while True:
    n = int(input('Enter the number of pennies from 0 to 999: '))

    def compare(n2):
        n2 = n % 10
        if n2 == 1 :
            print(f'{n} копейка')
        elif n2 >= 2 and n2 <= 4 :
            print(n, 'копейки')
        else :
            print(n, 'копеек')

    if n >= 11 and n <= 14 or (n % 100) >= 11 and (n % 100) <= 14 :
        print(n, 'копеек')
    elif n > 100 :
        n2 = n % 100 
        compare(n2)
    else :
        compare(n)

    # n2 = n % 10
    # print(n2)