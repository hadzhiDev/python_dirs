ar = [5, 5, 1, 2, 3, 4, 5, 6, 7]

def create_phone_number(arr):
    phone_number = '+996 ('
    for i in range(len(arr)):
        if i == 2:
            phone_number += f'{arr[i]}) '
        elif i == 5:
            phone_number += f'{arr[i]}-'
        else:
            phone_number += f'{arr[i]}'
    return phone_number

print(create_phone_number(ar))