day = int(input('Enter your birthday: '))
month = int(input('Enter your month of birth: '))

if month == 1 and day >= 20 and day <= 31 or month == 2 and day <= 18 and day > 0 :
    print('Aquarius')
elif month == 2 and day >= 19 and day <= 28 or month == 3 and day <= 20 and day > 0 :
    print('Pisces')
elif month == 3 and day >= 21 and day <= 31 or month == 4 and day <= 19 and day > 0 :
    print('Aries')
elif month == 4 and day >= 20 and day <= 30 or month == 5 and day <= 20 and day > 0 :
    print('Taurus')
elif month == 5 and day >= 21 and day <= 31 or month == 6 and day <= 21 and day > 0 :
    print('Gemini')
elif month == 6 and day >= 22 and day <= 30 or month == 7 and day <= 22 and day > 0 :
    print('Cancer')
elif month == 7 and day >= 23 and day <= 31 or month == 8 and day <= 22 and day > 0 :
    print('Leo')
elif month == 8 and day >= 23 and day <= 31 or month == 9 and day <= 22 and day > 0 :
    print('Virgo')
elif month == 9 and day >= 23 and day <= 30 or month == 10 and day <= 22 and day > 0 :
    print('Libra')
elif month == 10 and day >= 23 and day <= 31 or month == 11 and day <= 22 and day > 0 :
    print('Scorpio')
elif month == 11 and day >= 23 and day <= 30 or month == 12 and day <= 21 and day > 0 :
    print('Sagittarius')
elif day == 0 or month == 0 or day > 31 or month > 12 :
    print('Error')
else :
    print('Capricorn')