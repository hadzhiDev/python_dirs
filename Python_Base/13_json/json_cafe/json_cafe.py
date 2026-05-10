import json

file = open('/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/Python_Base/13_json/json_cafe/cafe_data.json', 'r+')
data = file.read()
res = json.loads(data)

# def listOfFood(temp, idx, list, ques):
#     for item in list :
#         idx = list.index(item)
#         temp += f"""{idx + 1}) {item['name']} \n"""
#     input_food = input(f"""{ques} {temp}""")

while True:
    temp = '\n'
    crud = int(input(f"""1 - Create
2 - Read
3 - Update
4 - Delete
5 - Exit                   
Choose option: """))
    if crud == 1 :
        new_name = input('New name of the new food is: ')
        new_price = int(input('New price of the new food is: '))
        new_food = {"name": new_name, "price": new_price}
        res["emp_details"].append(new_food)
        file.seek(0)
        json.dump(res, file, indent = 4)
        print(f'New food was created {new_food["name"]} {new_food["name"]}')
    elif crud == 2 :
        for item in res["emp_details"] :
            idx = res["emp_details"].index(item)
            temp += f"""{idx + 1}) {item['name']} \n"""
        print(temp)
        continue
    elif crud == 3 :
        # ques = 'Which food do you want to edit?'
        # listOfFood(temp, idx, res["emp_details"], ques)
        for item in res["emp_details"] :
            idx = res["emp_details"].index(item)
            temp += f"""{idx + 1}) {item['name']} \n"""
        edit_food = input(f"""Which food do you want to edit? {temp}""")
        for item in res["emp_details"] :
            idx = res["emp_details"].index(item)
            if int(edit_food) - 1 == idx :
                edit_name = input('Write the new food name: ')
                edit_price = int(input('Write the new food price: '))
                item['name'], item['price'] = edit_name, edit_price
                file.seek(0)
                json.dump(res, file, indent = 4)
                print(item)
    elif crud == 4 :
        for item in res["emp_details"] :
            idx = res["emp_details"].index(item)
            temp += f"""{idx + 1}) {item['name']} \n"""
        which_food = input(f"""Which food do you want to delete? {temp}""")
        for item in res["emp_details"] :
            idx = res["emp_details"].index(item)
            if int(which_food) - 1 == idx :
                res["emp_details"].remove(item)
                file.seek(0)
                json.dump(res, file, indent = 4)
        print(temp)   
    elif crud == 5:
        print('Good-bye !')
        break
file.close()