def user(x):
    return x % 2 == 0
list1 = [ 2, 0, 1, 3, 4, 5, 6, 7, 8, 0,]
list2 = [ 2, 0, 1, 3, 4, 5, 6, 7, 8, 0, ' ', '', 'hello', [5], [],]
# print(list1)
# print('--------')

b = list(filter(user, list1))
# print(b)

b2 = list(filter(lambda x: x > 2, list1))
print(b2)

b3 = [i for i in list1 if i > 2 and i < 8]
# print(b3)

b4 = list(filter(bool, list2))
# print(b4)

list3 = ['potato', 'carrot', 'dhdgyfd', 'ejdfjyf', 'Hojiakbar']
b5 = list(filter(lambda x: len(x) > 6, list3))
# print(b5)

deigits = '76e76fu5e758iGFFJC76hjJ8'

b = list(filter(str.isdigit, deigits))
b2 = list(filter(str.isalpha, deigits))
b3 = list(filter(str.isupper, deigits))
b4 = list(filter(str.islower, deigits))
# print(b)
# print(b2)
# print(b3)
# print(b4)

dic = {
    'Moscow': 800,
    'LA': 750,
    'SF': 400,
    'Chicago': 500,
    'Sp': 8900,
}

b = list(filter(lambda x: dic[x]>700, dic))
# print(b)
