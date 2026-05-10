class Question:
    def __init__(self, title, answers, idx) -> None:
        self.idx = idx
        self.title = title
        self.answers = answers


class CartManager:
    result = 0

    def __init__(self, test) -> None:
        self.test = test

    def start(self):
        while True:
            test_run = int(input(self.makeMessage()))
            if test_run <= 0:
                print(self.result)
                print("Good bye!")
                break
            else:
                self.runTest()
                print(f"Your total point is: {self.result}")
                again = input('Wanna take the test agin? y or n: ')
                if again == 'y':
                    continue
                else :
                    break

    def makeMessage(self):
        message = "Good luck !\n 0) Exit\n 1) Run the test: "
        return message

    def runTest(self):
        for item in self.test:
            idx = self.test.index(item)
            temp = f"\n {idx + 1}) {item.title} \n"
            for variant in item.answers:
                idx = item.answers.index(variant)
                temp += f"""{idx + 1}) {variant['value']} \n"""
            variants = int(input(temp))
            for item3 in item.answers:
                indcd = item.answers.index(item3)
                if variants == indcd + 1 and item3["is_true"]:
                    self.result += 3
        return self.result

test = [
    Question(
        "How many countries in the Europe? ",
        [
            {"value": "200", "is_true": False},
            {"value": "44", "is_true": True},
            {"value": "193", "is_true": False},
            {"value": "120", "is_true": False},
        ],
        0,
    ),
    Question(
        "How many countries in the world? ",
        [
            {"value": "200", "is_true": False},
            {"value": "300", "is_true": False},
            {"value": "193", "is_true": True},
            {"value": "500", "is_true": False},
        ],
        1,
    ),
    Question(
        "Who is the fist programmer? ",
        [
            {"value": "Benjamin Frnaklin", "is_true": False},
            {"value": "Leonardo da Vinci", "is_true": False},
            {"value": "Nikola Tesla", "is_true": False},
            {"value": "Ada Lovelace", "is_true": True},
        ],
        2,
    ),
]

manager = CartManager(test)
manager.start()
