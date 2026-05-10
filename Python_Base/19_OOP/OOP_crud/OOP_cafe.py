import datetime
import json
import OOP_crud

# class CRUD():
#     def __init__(self) -> None:
#         pass

class Food():
    def __init__(self, name, price) -> None:
        self.name = name
        self.price = price

class Order():
    def __init__(self, food: Food, quantity: int) -> None:
        self.food = food
        self.quantity = quantity

    @property
    def total_price(self):
        return self.food.price * self.quantity

class CartManager():
    
    cart = []

    def __init__(self, menu, file) -> None:
        self.menu = menu
        self.file = file

    def start(self):
        while True:
            option = int(input(self.makeMessage()))
            if option <= 0:
                print("Good bye!")
                break
            elif option == 1:
                with open(
                    '/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/19_OOP/OOP_crud/users.json', 
                    'r+'
                ) as file:
                    data = json.loads(file.read())
                    login_username = input('Enter your username: ')
                    login_password = input('Enter your password: ')
                    for item in data:
                        if item[0] == login_username and item[5] == login_password:
                            self.crudFunc()
                        else:
                            print('User not found')
            elif option == 2:
                self.orderFood()

    def crudFunc(self):
        # with open(
        #     "/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/19_OOP/OOP_crud/food.json",
        #     "r+",
        # ) as file:
            while True:
                crud = int(input(f"""Welcome!\n1 - Create\n2 - Read\n3 - Update\n4 - Delete\n5 - Exit\n"""))
                if crud == 1 :
                    new_food_name = input('New name of the new food is: ')
                    new_food_price = int(input('New price of the new food is: '))
                    new_food = [new_food_name, new_food_price]
                    self.menu.append(new_food)
                    self.file.seek(0)
                    json.dump(self.menu, self.file, indent = 4)
                    print(f'New food was created {new_food[0]} {new_food[1]}')
                elif crud == 2 :
                    print(self.manuFunc())
                    continue
                elif crud == 3 :
                    edit_food = input(f"""Which food do you want to edit?\n{self.manuFunc()}""")
                    for item in self.menu :
                        idx = self.menu.index(item)
                        if int(edit_food) - 1 == idx :
                            edit_name = input('Write the new food name: ')
                            edit_price = int(input('Write the new food price: '))
                            item.name, item.price = edit_name, edit_price
                            # self.file.seek(0)
                            # json.dump(self.menu, self.file, indent = 4)
                            print(item)
                elif crud == 4 :
                    which_food = input(f"""Which food do you want to delete?\n{self.manuFunc()}""")
                    for item in self.menu :
                        idx = self.menu.index(item)
                        if int(which_food) - 1 == idx :
                            self.menu.remove(item)
                            # self.file.seek(0)
                            # json.dump(self.menu, file, indent = 4)
                    print(f'{item} was deleted!')   
                elif crud == 5:
                    print('Good-bye !')
                    break
    

    def orderFood(self):
        while True:
            choose_food = int(input(f"Please select food to order:\n{self.manuFunc()}"))
            if choose_food <= 0 or choose_food > int(len(self.menu)):
                print(f"Your total price is: {self.totalPrice} som")
                break
            ordered = self.menu[choose_food - 1]
            quantity = int(input("How much do you want ? "))
            self.cart.append(Order(ordered, quantity))

    def manuFunc(self):
        food_list = ''
        for item in self.menu:
            idx = self.menu.index(item)
            food_list += f"{idx + 1}) {item.name} - {item.price}\n"
        return food_list
            

    def makeMessage(self):
        message = "Hi there! Please choose one option: "
        message += "\n 0) Exit \n1) Go into the Crud system. \n2) Select food to order.\n"
        return message
    
    @property
    def totalPrice(self):
        return sum(item.total_price for item in self.cart)


with open(
    "/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/19_OOP/OOP_crud/food.json",
    "r+",
) as file:
    data = json.loads(file.read())
    # file.seek(0)
    new_list = []
    for item in data:
        new_obj = Food(item[0], item[1])
        new_list.append(new_obj)

    run = CartManager(new_list, file)
    run.start()

    file.seek(0)
    json.dump(data, file, indent = 4)

