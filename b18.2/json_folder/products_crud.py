# import json
from json import loads, dumps

# users = [
#     {"name": "Hoji", "age": 22},
#     {"name": "Tillo", "age": 28},
# ]


products = '''
    [
        {"name": "iPhone15", "price": 35000},
        {"name": "iPhone16", "price": 45000}
    ]
'''

print(type(products)) # str

products_list = loads(products)

print(type(products_list)) # list



while True:
    action = int(input("""
Select action:
1) Read Products
2) Add product
3) Update
4) Delete
5) Exit  
"""))
    if action == 1:
        for i, product in enumerate(products_list):
            print(i + 1, product["name"], product['price'], 'Сом')
