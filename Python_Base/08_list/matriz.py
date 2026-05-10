arr = [
    [1, 3, 4, 5],
    [2, 4, 5, 8],
    [3, 6, 7, 9]
]
print(arr)
print('--------')
new_arr = []

for i in range(0, len(arr[0])):
    new_arr.append([])

for item in arr:
    for item_inner in item:
        for new_item in new_arr:
            if item.index(item_inner) == new_arr.index(new_item):
                new_item.append(item_inner)

print(new_arr)
