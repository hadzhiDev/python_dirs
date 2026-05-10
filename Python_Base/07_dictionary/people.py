arr = [
    {'name': 'Hojiakbar', 'group': 'c'},
    {'name': 'Amantur', 'group': 'a'},
    {'name': 'Oroz', 'group': 'b'},
    {'name': 'Muhammad', 'group': 'a'},
    {'name': 'Muhammad Ali', 'group': 'c'},
    {'name': 'Umar', 'group': 'b'},
    {'name': 'Baybolot', 'group': 'c'},
    {'name': 'Rakhmatulloh', 'group': 'c'},
    {'name': 'Ulan', 'group': 'a'},
    {'name': 'Ula2', 'group': 'd'},
    {'name': 'Ula2', 'group': 'd'},
    {'name': 'Ula2', 'group': 'h'},
]

count_group = {}

for student in arr:
    if count_group.get(student['group'], None) is None:
        count_group[student['group']] = 1
    else:
        count_group[student['group']] = count_group[student['group']] + 1




# print(count_group)


# def args_and_kwargs(name, age, *args, **kwargs):
#     print(name, age, args, kwargs)


# args_and_kwargs('hoji', 20, 'Muhammad', 'Muhammad', 'Muhammad', 'Muhammad', 'Muhammad', group='d', height=177)