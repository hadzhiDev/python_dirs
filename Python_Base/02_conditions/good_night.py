hours = int(input('Enter the hour: '))
minutes = int(input('Enter the minute: '))

if hours >= 5 and  hours < 12 :
    print('Good morning !')
elif hours >= 12 and hours < 18 and minutes >= 0 or hours == 17  and minutes < 30:
    print('Good afternoon !')
elif hours == 17 and minutes >= 30 or hours == 22 and minutes < 30 and minutes >= 0 or hours > 17 and hours < 22:
    print('Good Evening !')
elif hours >= 24 or minutes >= 60 or hours == None:
    print('Eroor !')
else :
    print('Good night !')

