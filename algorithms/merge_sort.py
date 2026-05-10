from colorama import Fore, Back, Style

def mergeSort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        l = arr[:mid]
        # print(l)
        r = arr[mid:]
        # print(r)
        mergeSort(l)
        mergeSort(r)

        i = j = k = 0

        while i < len(l) and j < len(r):
            if l[i] < r[j]:
                arr[k] = l[i]
                i += 1
            else :
                arr[k] = r[j]
                j += 1
            k += 1
            # print(l)
            # print(r)

        while i < len(l):
            arr[k] = l[i]
            i +=1 
            k +=1 

        while j < len(r):
            arr[k] = r[j]
            j +=1 
            k +=1 
        print(l)
        print(r)
        # print(arr)
    return arr

lis = [7, 5, 6, 54, 3, 23, 45, 7, 8]
print(lis)
res = mergeSort(lis)
print(res)