# Создайте программу-тест.

# Сделайте 5 вопросов в виде словарей (как в примере).

# Показывайте вопросы пользователю по одному.

# У каждого вопроса должно быть 4 варианта ответа.

# Пользователь выбирает один вариант (вводит число).

# Если выбранный вариант правильный (is_true = True) → он получает 3 балла.

# Если неправильный → 0 баллов.

# В конце теста нужно вывести:

# Your result: <количество баллов>

# Программа должна:

# проходить по всем вопросам через цикл

# считать общие баллы

# показывать итоговый результат в конце

questions = [
    {
        "title": "Сколько континентов в мире?",
        "variants": [
            {"answer": 4, "is_true": False},
            {"answer": 5, "is_true": False},
            {"answer": 7, "is_true": False},
            {"answer": 6, "is_true": True},
        ]
    },
    {

        "variants": [
            {"answer": "Ош", "is_true": False},
            {"answer": "Бишкек", "is_true": True},
            {"answer": "Нарын", "is_true": False},
            {"answer": "Талас", "is_true": False},
        ]
    },
    {
        "title": "Сколько дней в неделе?" , 
    },
]


class Question:
    def __init__(self, title, variants):
        self.title = title
        self.variants = variants


class Variant:
    def __init__(self, answer, is_true):
        self.answer = answer
        self.is_true = is_true



questions = [
    Question(
        title="Сколько континентов в мире?",
        variants=[
            Variant(4, False),
            Variant(2, False),
            Variant(7, False),
            Variant(6, True),
        ]
    ),
    Question(
        # title="Какой язык программирования мы изучаем?",
        variants=[
            Variant("Java", False),
            Variant("Python", True),
            Variant("JavaScript", False),
            Variant("C++", False),
        ]
    ),
]





score = 0

for q in questions:
    print("\n" + q["title"])

    for i, v in enumerate(q["variants"], start=1):
        print(i, "-", v["answer"])

    user_answer = int(input("Выберите вариант (1-4): "))

    if q["variants"][user_answer - 1]["is_true"]:
        score += 3
        print("Правильно! +3 балла")
    else:
        print("Неправильно")

print("\nYour result:", score)
