import json

file = open('/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/19_OOP/OOP_crud/food.json', 'r+')
data = json.loads(file.read())

def manuFunc():
    food_list = ''
    for item in data:
        idx = data.index(item)
        food_list += f"{idx + 1}) {item[0]} - {item[1]}\n"
    return food_list

def crudFunc():
    while True:
        crud = int(input(f"""Welcome!\n1 - Create\n2 - Read\n3 - Update\n4 - Delete\n5 - Exit\n"""))
        temp = '\n'
        if crud == 1 :
            new_food_name = input('New name of the new food is: ')
            new_food_price = int(input('New price of the new food is: '))
            new_food = [new_food_name, new_food_price]
            data.append(new_food)
            file.seek(0)
            json.dump(data, file, indent = 4)
            print(f'New food was created {new_food[0]} {new_food[1]}')
        elif crud == 2 :
            print(manuFunc())
            print(temp)
            continue
        elif crud == 3 :
            edit_food = input(f"""Which food do you want to edit?\n{manuFunc()}""")
            for item in data :
                idx = data.index(item)
                if int(edit_food) - 1 == idx :
                    edit_name = input('Write the new food name: ')
                    edit_price = int(input('Write the new food price: '))
                    item[0], item[1] = edit_name, edit_price
                    file.seek(0)
                    json.dump(data, file, indent = 4)
                    print(item)
        elif crud == 4 :
            which_food = input(f"""Which food do you want to delete?\n{manuFunc()}""")
            for item in data :
                idx = data.index(item)
                if int(which_food) - 1 == idx :
                    data.remove(item)
                    file.seek(0)
                    json.dump(data, file, indent = 4)
        elif crud == 5:
            print('Good-bye !')
            break
# crudFunc()
file.close()