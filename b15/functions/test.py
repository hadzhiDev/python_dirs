tests = [
    {
        "question": "Сколько стран в мире?",
        "answer": 194,
        "varints": {
            "a": 300,
            "b": 150,
            "c": 250,
            "d": 194,
        }
    },
    {
        "question": "Столица Франции?",
        "answer": "Париж",
        "varints": {
            "a": "Лондон",
            "b": "Берлин",
            "c": "Париж",
            "d": "Рим",
        }
    },
    {
        "question": "Сколько континентов на Земле?",
        "answer": 7,
        "varints": {
            "a": 5,
            "b": 6,
            "c": 7,
            "d": 8,
        }
    },
    {
        "question": "Кто написал 'Войну и мир'?",
        "answer": "Лев Толстой",
        "varints": {
            "a": "Фёдор Достоевский",
            "b": "Александр Пушкин",
            "c": "Лев Толстой",
            "d": "Антон Чехов",
        }
    },
    {
        "question": "Какой элемент обозначается символом 'O' в таблице Менделеева?",
        "answer": "Кислород",
        "varints": {
            "a": "Золото",
            "b": "Кислород",
            "c": "Серебро",
            "d": "Азот",
        }
    }
]


def convert_test_to_str(t):
    quest = f"{t["question"]} \n"
    for key, val in t["varints"].items():
        quest += f"\n {key}: {val}"

    return quest


point = 0
correct_count = 0


def check_answer(answer, t):
    if t["varints"][answer] == t["answer"]:
        print("правильно !",)
        return 3
    else:
        print("неправильно", )
        return 0
    

input("Welcome To Test \n")

for test in tests:
    res = convert_test_to_str(test)

    users_answer = input(res + '\n')
    
    point += check_answer(users_answer, test)

print("Ваш общий балл: ", point)

