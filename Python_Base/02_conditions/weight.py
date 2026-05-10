height = int(input('Введите рост в см: '))
weight = int(input('Введите вес в кг: '))

height -= 100

if weight == height :
    print('ваш вес оптимален')
elif weight < height :
    print(f'Вам надо поправиться на {height - weight} кг')
else :
    print(f'Вам надо похудеть на {weight - height} кг')