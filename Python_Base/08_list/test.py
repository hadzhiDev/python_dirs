test = {
    'title': 'Programing test',
    'desc': 'edjcgedc',
    'questions': [
        {
            'title': 'How many countries in the world? ',
            'answers': [
                {'value': '200', 'is_true': False},
                {'value': '300', 'is_true': False},
                {'value': '193', 'is_true': True},
                {'value': '500', 'is_true': False},
            ]
        },
        {
            'title': 'How many countries in the world? ',
            'answers': [
                {'value': '200', 'is_true': False},
                {'value': '300', 'is_true': False},
                {'value': '193', 'is_true': True},
                {'value': '500', 'is_true': False},
            ]
        },
        {
            'title': 'How many countries in the world? ',
            'answers': [
                {'value': '200', 'is_true': False},
                {'value': '300', 'is_true': False},
                {'value': '193', 'is_true': True},
                {'value': '500', 'is_true': False},
            ]
        },
        {
            'title': 'How many countries in the world? ',
            'answers': [
                {'value': '200', 'is_true': False},
                {'value': '300', 'is_true': False},
                {'value': '193', 'is_true': True},
                {'value': '500', 'is_true': False},
            ]
        },
    ]
}

test1 = input('Do you want to take the test? y or n: ')

def run_test(questions): 
    while True:
        result = 0
        for question in questions:
            temp = f"{question['title']} \n"
            for idx, variant in enumerate(question['answers']):
                temp += f"{idx + 1}) {variant['value']} \n"
            answers = input(temp)
            
            for idx, variant in enumerate(question['answers']):
                if int(answers) == idx + 1 and variant['is_true']: result += 3

        print('Your total point: ', result)
        test_again = input('Do you want to take the test again? y or n: ')

        if test_again == 'y': continue
        else: break



if test1 == 'y':
    run_test(test['questions'])

    # while True :
    #     result = 0
    #     for item in test['questions'] :
    #         temp = f"""{item['title']} \n"""
    #         for item2 in item['answers'] :
    #             idx = item['answers'].index(item2)
    #             temp += f"""{idx + 1}) {item2['value']} \n"""
    #         an = input(temp)
    #         for item3 in item['answers'] :
    #             indcd = item['answers'].index(item3)
    #             if int(an) == indcd + 1 and item3['is_true'] :
    #                 result += 3
    #     print(result)
    #     test_again = input('Do you want to take the test again? y or n: ')
    #     if test_again == 'y' :
    #         continue
    #     else :
    #         break