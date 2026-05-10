from random import randrange

arr = [
    [2, 999, 10, 233, 545, 34],
    [98, 108, 34, 232, 352, 34],
    [238, 83, 56, 542, 112, 343],
    [28, 83, 523, 72, 52, 63],
]

def sort_odd_even(array):
    odd = []
    even = []
    for item in array:
        even.append(item) if item % 2 == 0 else odd.append(item)
    return even+odd

def qsort(array):
    if len(array) < 2: 
        return array
    else:
        pivot = array.pop(randrange(len(array)))
        less = [i for i in array if i<=pivot]
        more = [i for i in array if i>pivot]
        return qsort(less) + [pivot] + qsort(more)
    
def run(array):
    new_arr = []
    new_matrix = []

    for i in range(len(array)):
        for j in range(len(array[i])):
            new_arr.append(array[i][j])
        new_matrix.append([])

    sorted_arr = sort_odd_even(qsort(new_arr))

    start = 0
    stop = len(sorted_arr) // len(array)
    edced = len(sorted_arr) // len(array)
    for j in range(len(new_matrix)):
        for i in range(start, stop):
            new_matrix[j].append(sorted_arr[i])
        start += edced
        stop += edced
    return new_matrix

print(run(arr))