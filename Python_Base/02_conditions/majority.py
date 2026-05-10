from random import randrange

def qsort(array):
    if len(array) < 2:
        return array
    else:
        pivot = array.pop(randrange(len(array)))
        less = [i for i in array if i<=pivot]
        more = [i for i in array if i>pivot]
        return qsort(less) + [pivot] + qsort(more)


nums = [3, 2, 3, 3, 3, 34, 5, 34, 5, 4,]
newList = qsort(nums)
print(newList[-1])


