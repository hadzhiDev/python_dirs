minute = int(input('How many minutes did you talk? '))
day = input('Which day did you talk? ')

total = minute * 2.3
total2 = 0

if day == '6' or day == '7' :
    total2 = (total * 20) / 100
    total -= total2
    print(total)
elif day > '7' :
    print('Error')
else :
    print( total)

