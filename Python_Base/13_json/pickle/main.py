import pickle
import json


class Fruit:
    def __init__(self, name: str, calories: float):
        self.name = name
        self.calories = calories

    def describe_fruit(self):
        print(self.name, self.calories, sep=': ')


if __name__ == '__main__':

    # with open('banana2.json', 
    #         'w') as file:
    #     data = {'name': fruit.name, 'calories': fruit.calories}
    #     json.dump(data, file)

    # with open('banana.json', 
    #         'r') as file:
    #     data = json.load(file)
    #     print(data)


    ############## pickle

    # with open('data.pickle', 'wb') as file:
    #     pickle.dump(fruit, file)

    with open('data.pickle', 'rb') as file:
        fruit: Fruit = pickle.load(file)

    fruit.describe_fruit()

    fruit.calories += 300
    fruit.describe_fruit()

    with open('data.pickle', 'wb') as file:
        pickle.dump(fruit, file)