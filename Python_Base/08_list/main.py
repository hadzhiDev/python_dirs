#  LIST 
# a = [1, 2, 3, 4, 5, [2, 3, 4], True, 'str', 5.5, {1:'one'}]
# print(a)
# for i in 

list1 = [5, 10, 15, 20, 25, 50, 20]

index = list1.index(20)
list1[index] = 200
# print(list1)

list2 = ['Mike', '', "Emma", "Kelly", "", "Brad"]
rest_list = list(filter(None, list2))
# print(rest_list)

aList = [1, 2, 3, 4, 5, 6, 7]
# aList = [x * x for x in aList]
balo = []
for x in aList :
    x *= x
    balo.append(x)
# print(balo)

list4 = [5, 20, 15, 20, 25, 50, 20]

def removeValue(sampleList, val) :
    return [value for value in sampleList if value != val]
    # for value in sampleList :
    #     if value != val :
    #         return value
rest_list2 = removeValue(list4, 20)
# print(rest_list2)

aList2 = [100, 200, 300, 400, 500]
# aList2 = aList2[::-1]
print(aList2[::-1])