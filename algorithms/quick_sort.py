from random import randrange

def qsort(array):
    if len(array) < 2:
        return array
    else:
        # pivot = array.pop(0)
        pivot = array.pop(randrange(len(array)))
        less = [i for i in array if i<=pivot]
        more = [i for i in array if i>pivot]
        print(f"{qsort(less)} + {[pivot]} + {qsort(more)}")
        return qsort(less) + [pivot] + qsort(more)
    
if __name__ == '__main__':
    array = [9, 3, 8, 10, 4, 7, 54, 2, 5, 1]
    print(array)
    newList = qsort(array)
    print(newList)
    # print(newList[-1])
    # array2 = list(range(20))
    # print(array2)
    # print(qsort(array2))