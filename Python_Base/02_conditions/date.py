date_input = input('Enter the full date, dd mm yyyy: ')
date = date_input.split(' ')
months31 = [1, 3, 5, 7, 8, 10]
months30 = [4, 6, 9, 11]

day = int(date[0])
month = int(date[1])
year = int(date[2])

def dateFun(day_fun, month, day) :
    if day == day_fun :
        day = 1
        month += 1
        print(day, month, year)
    elif  day < day_fun and day > 0:
        day += 1
        print(day, month, year)
    else :
        print('Error')

if month in months31 :
    dateFun(31, month, day)
elif month in months30 :
    dateFun(30, month, day)
elif month == 2 :
    if (year % 4) == 0 :
        dateFun(29, month, day)
    else :
        dateFun(28, month, day)
elif month == 12 :
    if day == 31 :
        day = 1
        month = 1
        year += 1
        print(day, month, year)
    elif  day < 31 and day > 0:
        day += 1
        print(day, month, year)
    else :
        print('Error')