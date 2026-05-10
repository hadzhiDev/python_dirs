n = float(input('Enter the n: '))
mr_of_eng = int(input("""Choose the English measure of length
1 - inch
2 - foot
3 - yard 
"""))
mr_of_ac = int(input("""Choose the Acceptance measure of length
1 - mm
2 - sm
3 - m 
4 - km 
"""))
inch = 2.54
foot = inch * 12
yard = foot * 3
summ = 0

def division(measure) :
    if mr_of_ac == 1 :
        summ = (n * measure) * 10
        print(f'{summ} mm')
    elif mr_of_ac == 2 :
        summ = n * measure
        print(summ, 'sm')
    elif mr_of_ac == 3 :
        summ = (n * measure) / 100
        print(summ, 'm')
    elif mr_of_ac == 4 :
        summ = (n * measure) / 100000
        print(summ, 'km')

if mr_of_eng == 1 :
    division(inch)
elif mr_of_eng == 2 :
    division(foot)
elif mr_of_eng == 3 :
    division(yard)