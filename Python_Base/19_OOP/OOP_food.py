import datetime


class Food:
    def __init__(self, name, price) -> None:
        self.id = datetime.datetime.now()
        self.name = name
        self.price = price


class Cart:
    def __init__(self, food: Food, quantity: int) -> None:
        self.food = food
        self.quantity = quantity

    @property
    def total_price(self):
        return self.food.price * self.quantity


class CartManager:
    cart = []

    def __init__(self, food) -> None:
        self.food = food

    def start(self):
        while True:
            foodIdx = int(input(self.makeMessage()))
            if foodIdx <= 0:
                print(self.totalPrice)
                print("Good bye!")
                break
            foodIdx -= 1
            try:
                food = self.food[foodIdx]
                quantity = int(input("How much do you want ? "))
                self.cart.append(Cart(food, quantity))
            except IndexError:
                print("Food not found")

    def makeMessage(self):
        message = "Welcome!\nPlease select food to order:"
        message += "\n 0) Exit"
        for item in self.food:
            idx = self.food.index(item)
            message += f"\n {idx + 1}) {item.name} - {item.price}"
        message += "\n"
        return message

    @property
    def totalPrice(self):
        return sum(item.total_price for item in self.cart)


food = [
    Food("Lagman", 200),
    Food("Maanty", 23),
]

manager = CartManager(food)
manager.start()
