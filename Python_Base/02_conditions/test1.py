test = input('Do you want to take the test? y or n: ')

if test == 'y' :
    while True :
        result = 0
        question1 = int(input("""How many countries in the world?
1 - 300, 
2 - 250, 
3 - 193, 
4 - 450 """))
        question2 = int(input("""How many countries in the world? 
1) 300, 
2 - 250, 
3 - 193, 
4 - 450 """))
        question3 = int(input("""How many countries in the world? 
1) 300, 
2 - 250, 
3 - 193, 
4 - 450 """))
        question4 = int(input("""How many countries in the world? 
1 - 300, 
2 - 250, 
3 - 193, 
4 - 450 """))
        question5 = int(input("""How many countries in the world? 
1 - 300, 
2 - 250, 
3 - 193, 
4 - 450 """))
        if question1 == 3 : result += 3
        if question2 == 3 : result += 3
        if question3 == 3 : result += 3
        if question4 == 3 : result += 3
        if question5 == 3 : result += 3
        print(f'Your total point is: {result}')
        test_again = input('Do you want to take the test again? y or n: ')
        if test_again == 'y' : continue
        else : break
else :
    print('Good by !')