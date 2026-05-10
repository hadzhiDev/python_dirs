a = "(()()))("

# def correct(strr):
#     count = 0
#     for i in strr:
#         if i == '(':
#             count += 1
#         else:
#             count -= 1
#         if count == -1:
#             return False
#     if count == 0:
#         return True
#     else:
#         return False

# print(correct(a))

hoji = {'hoji': 20}


djc = hoji.items()
djc2 = hoji.values()
djc3 = hoji.keys()
djc4 = hoji.clear()
djc5 = hoji.copy()
djc6 = dict.fromkeys(['hoji', 'muhammad'], 10) ## use random
djc7 = hoji.copy()
djc8 = hoji.pop('hoji')
# djc7 = {'hoji': 20}.copy()

# print(djc)
# print(djc2)
# print(djc3)
# print(djc4)
# print(djc5)
# print(djc6)
# print(djc7)
print(djc8, hoji)