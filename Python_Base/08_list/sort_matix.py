array = [
    [2, 999, 10, 233, 545, 34],
    [98, 108, 34, 232, 352, 34],
    [238, 83, 56, 542, 112, 343],
    [28, 83, 523, 72, 52, 63],
]

def bubble_sort(array: list):
    for i in range(len(array)):
        for j in range(len(array)-i-1):
            if array[j] < array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
    return array

def sort_matrix(arr):
    new_arr = []
    new_matrix = []

    for i in range(len(arr)):
        for j in range(len(arr[i])):
            new_arr.append(arr[i][j])
        new_matrix.append([])

    sorted_arr = bubble_sort(new_arr)

    start = 0
    stop = len(sorted_arr) // len(arr)
    edced = len(sorted_arr) // len(arr)
    for j in range(len(new_matrix)):
        for i in range(start, stop):
            new_matrix[j].append(sorted_arr[i])
        start += edced
        stop += edced
    return new_matrix

print(sort_matrix(array))
