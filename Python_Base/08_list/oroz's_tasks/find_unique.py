array = [2, 2, 2, 5, 2, 2, 2, 2]
array2 = ['a', 'a', 'a', 'b', 'a', 'a', 'a', 'a']

def find_unique(arr):
    for i in arr:
        for j in arr:
            if i != j:
                return j

def find_unique_and_del(arr):
    for i in arr:
        for j in arr: 
            if i == j:
                arr.remove(j)
    print(arr)

find_unique_and_del(array2[:])
            
# print(find_unique(array))
print(find_unique(array2))