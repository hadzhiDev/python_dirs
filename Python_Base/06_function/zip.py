list1 = [5, 6, 7, 8, 9]
list2 = [500, 600, 700, 800, 900]
list3 = 'abcd'

for i in range(4):
    print(list1[i], list2[i])

zip_ob = zip(list1, list2)
print(zip_ob) # <zip object at 0x1010d6300>
print(list(zip_ob)) ## [(5, 500), (6, 600), (7, 700), (8, 800), (9, 900)]

rez = zip(list1, list2, list3)

col1, col2, col3 = zip(*rez)
print(col1, col2, col3)
