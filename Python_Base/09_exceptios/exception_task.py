star = {
    'name': 'Khabib',
    'age': 34,
    'wifes_age': 30,
    'num_of_children': 3
}


# if num == 0 :
#     raise ValueError('You cannot divide this number')



num = int(input('Enter your favorite number: '))
try:
    print(star['age'] / num, f'your num divided by {star["name"]}s name')
except ZeroDivisionError as error:
    print('You cannot divide this number')
que2 = int(input('Enter number of Khabibs children: '))
if que2 != star['num_of_children']:
    raise ValueError('Your answer is wrong')
else:
    print('Khabib has', star['num_of_children'], 'children')
que3 = int(input('Enter age of Khabibs wife: '))
if que3 != star['wifes_age']:
    raise ValueError('Your answer is wrong')
else:
    print('Khabibs wife', star['num_of_children'], 'years old')



# except FloatingPointError as error:
#     print('jecvhed')
    