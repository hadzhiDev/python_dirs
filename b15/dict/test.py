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

point = 0
correct_count = 0
input("Welcome To Test \n")

for test in tests:

    quest = f"{test["question"]} \n"
    for key, val in test["varints"].items():
        quest += f"\n {key}: {val}"


    users_answer = input(quest + '\n')


    if test["varints"][users_answer] == test["answer"]:
        point += 2
        correct_count += 1
        print("правильно !", point, '\n')
    else:
        print("неправильно", point, "\n")
    

print("Ваш общий балл: ", point, correct_count)





# nums = [2, 4, 5, 6, 10]
# strs = "12312312"


# for index, elem in enumerate(nums):
#     print(index, elem)

# for i in range(len(nums)):
#     print(i, nums[i])

# for num in nums:
#     print(num)