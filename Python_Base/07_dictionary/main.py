# dictionery - is variable object
# example :
# ex = {'key': 'value',}

# methods of dictionery :
# 1) clear() - ocheshayet slovar
# 2) copy() - vozvroshayet copyu slovarya
# 3) items() - vozvroshyayet pary (key, value)
# 4) keys() - vozvroshyayet keys v slovarye
# 5) pop() - udalyayet klyuch i vozvroshaet znacheniye
# 6) popitem() - udalyayet i vozvroshaet paru (key, value)
# 7) update() - updetes dictionery
# 8) values() - returns the value

# first = {
#     '1': 'srt', 
#     2: ['1', '2', '3'],
#     'second': {
#         '1': 2, '2': 3,
#     }
# }
# print(first['second']['2'])


# dic = {
#     'company': 'Prolab',
#     'Sudent': 'Hojiakbar',
#     'age': 20,
# }

# x = dic.get('company')
# dic['surname'] = 'Mamatbuvayev'
# dic['age'] = 25
# del dic['surname']  

# print(dic)

# clear() udlyayet iz slovarya all elms

# dic = {
#     'company': 'Prolab',
#     'Student': 'Hojiakbar',
#     'age': 20,
#     'Hoja': {
#         'name': 'Hoja', 
#         'age': 20
#     }
# }

# dic.clear()


# copy()

# dict = {1:'one',2: 'two', 3: 'three'}
# print(dict)
# dict[1]='odin'
# print(dict)

# dict.pop(1)
# print(dict)
# dict.popitem()
# print(dict)

dictt = {
    'ejdcbed': 'eded'
}

print(dictt['ejdcbed'])