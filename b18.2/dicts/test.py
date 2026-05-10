questions = [
    {
        "title": "Сколько континентов в мире?",
        "variants": [
            {"answer": 4, "is_true": False},
            {"answer": 5, "is_true": False},
            {"answer": 7, "is_true": True},
            {"answer": 6, "is_true": False},
        ]
    },
    {
        "title": "Сколько континентов в мире?",
        "variants": [
            {"answer": 4, "is_true": False},
            {"answer": 5, "is_true": False},
            {"answer": 7, "is_true": True},
            {"answer": 6, "is_true": False},
        ]
    },
    {
        "title": "Сколько континентов в мире?",
        "variants": [
            {"answer": 4, "is_true": False},
            {"answer": 5, "is_true": False},
            {"answer": 7, "is_true": True},
            {"answer": 6, "is_true": False},
        ]
    },
    {
        "title": "Сколько континентов в мире?",
        "variants": [
            {"answer": 4, "is_true": False},
            {"answer": 5, "is_true": False},
            {"answer": 7, "is_true": True},
            {"answer": 6, "is_true": False},
        ]
    },
    {
        "title": "Сколько континентов в мире?",
        "variants": [
            {"answer": 4, "is_true": False},
            {"answer": 5, "is_true": False},
            {"answer": 7, "is_true": True},
            {"answer": 6, "is_true": False},
        ]
    },
]


points = 0

def check_answer(reponse: int, vars):
    if reponse > 4:
        print("")

    if vars[reponse - 1]["is_true"]:
        return 3
    
    return 0


def make_text(q: dict) -> str:
    variants = q['variants']

    text = f"{q['title']} \n"
    
    for i, variant in enumerate(variants):
        text += f"{i + 1}) {variant['answer']} \n"

    return text



for question in questions:
    variants = question["variants"]
    text = make_text(question)
    user_response = input(text)

    points += check_answer(int(user_response), variants)
    


print("Your result: ", points)