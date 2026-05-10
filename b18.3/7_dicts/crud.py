products = [
    {"name": "iPhone 15", "price": 35000},
    {"name": "macBook pro m1", "price": 45000},
    {"name": "sumsung s26 ultra", "price": 135000},
    {"name": "Xiaomi 16Ultra", "price": 75000},
]


def show_products():
    print(f"\nКоличество товаров: {len(products)}")
    for i, product in enumerate(products):
        print(f'{i+1}) {product['name']} цена: {product["price"]}сом')


def create_product():
    pass

def delete_product():
    pass

def update_product():
    pass


while True:
    action = int(input("""
Welcome to CRUD Sytem.
Choose action 
1) Create product,
2) Show products
3) Update product price
4) Delete product
5) Exit
"""))
    
    if action == 1:
        pass

    if action == 2:
        show_products()

    if action == 3:
        print(f"\nКоличество товаров: {len(products)}")
        for i, product in enumerate(products):
            print(f'{i+1}) {product['name']} цена: {product["price"]}сом')

        product_num = int(input("Выберите товар: "))

        new_price = int(input("Введите новую цену: "))
     
    if action == 4:
        delete_product()
        
    if action == 5:
        break


names = ["Mustafa", "Muaz", "Dior", "Umar"]


# for i in range(len(names)):
#     print(i)

# for name in names:
#     print(name)

# for i, name in enumerate(names):
#     print(i, name)