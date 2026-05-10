strs = ["abca","aba","aaab"]
# strs = ["flower","flow","flight"]

prefixes = set()

def split_by_prefix(text: str):
    for j in range(len(text)):
        for i in range(len(text)):
            if text[j:i + 1] != '': 
                prefixes.add(text[j:i + 1]) 

for word in strs:
    split_by_prefix(word)

# print(prefixes)

# def find_commond_pref():
#     common_prefs = []
#     for prefix in prefixes:
#         for word in strs:
#             if word.count(prefix) >= 1:
#                 common_prefs.append({
#                     'prefix': prefix,
#                     'index': word.index(prefix)
#                 })
#     return common_prefs  

# print(find_commond_pref())

def find_commond_pref():
    common_prefs = []
    start_end = []
    for prefix in prefixes:
        def include():
            for word in strs:
                if word.count(prefix) < 1:
                    return False
            return True
        
        if include():
            for word in strs:
                start_end.append({
                    'prefix': prefix,
                    'index':  word.index(prefix)
                })
            common_prefs.append(prefix)
    if len(common_prefs) > 0:
        sorted_arr = []
        for start_end_elem in start_end:
            if max(common_prefs, key=len) == start_end_elem['prefix']:
                sorted_arr.append(start_end_elem)
        check_postion = sorted_arr[0]['index']
        for sorted_elem in sorted_arr:
            if check_postion != sorted_elem['index']:
                return ''
        return max(common_prefs, key=len)
    return ''

print(find_commond_pref())
