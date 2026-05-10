while True :
    num1 = int(input('Enter the first num: '))
    sign = input('Enter the sign: ')
    num2 = int(input('Enter the second num: '))

    if sign == '+' :
        print(num1 + num2)
    elif sign == '-':
        print(num1 - num2)
    elif sign == '*':
        print(num1 * num2)
    elif sign == '/':
        print(num1 / num2)
    else :
        print('error')

    again = input('do again? ')
    if again == 'n':
        break
    

