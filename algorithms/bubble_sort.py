

def bubble_sort(array):
    for i in range(len(array)):
        for j in range(len(array)-i-1):
            if array[j] < array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
            print(array)

if __name__ == '__main__':
    array = [9, 7, 8, 10, 54, 18, 3, 5, 7, 2, 5, 1]
    print(array)
    bubble_sort(array)


print('hojiakbar', 20, 30, sep=': ')


print(__name__, '__main__')