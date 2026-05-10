text = 'cffcfccffccfcffcfccfcffccffcfccf'
arr = []

def split_by_prefix(text):
    res = []
    for i in range(len(text)):
        res.append(text[0:i + 1])
    return res

for i in range(len(text)):
    prefixes = split_by_prefix(text[i:])
    prefixes.reverse()
    for j in prefixes:
        arr.append(j)

def find_unique_and_del(arr):
    for i in arr:
        for j in arr:
            if i == j:
                del j
                # arr.remove(j)
    return arr

arr =  find_unique_and_del(arr)
# most = 0
# rest = ''
# # def ehgjdc():
for prefix in arr:
    prefix_count = text.count(prefix)
    # print(prefix_count, prefix)
    if prefix_count > 1:
        for j in range(len(prefix)):
            coo = text.count(prefix[j])
            if coo > 1:
                idx = text.find(prefix)
                print(text[idx+1:])
        
# print(text)


# def split_by_prefix(text):
#     res = []
#     for i in range(len(text)):
#         res.append(text[0:i + 1])
#     return res


# prefixes = split_by_prefix(text)
# prefixes.reverse()

# new_set = set(arr)

# for prefix in new_set:
#     prefix_count = text.count(prefix)
#     if prefix_count > 1:
#         idx = text.find(prefix)
#         if idx == -1:
#             text = text[idx:len(prefix)]


# print(len(arr))