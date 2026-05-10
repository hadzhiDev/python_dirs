user = '''
{
    "name": "Hoji",
    "balance": 1000
}
'''

import json

print(type(user))

user_data = json.loads(user)

print(type(user_data))


def deposit(amount):
    """Внести деньги на счет"""

def withdraw(amount):
    """Вывести деньги со счета"""

def get_balance():
    sum = float(input("Введите сумму для вывода: "))
    if sum > user_data["balance"]:
        print(f"Недостаточно средств на балансе. Ваш баланс: {user_data['balance']} ")
    else:
        user_data["balance"] -= sum
        print(f"Вы успешно вывели {sum}. Ваш новый баланс: {user_data['balance']} ")
    """Показать баланс счета"""


while True:
    action = int(input("""
1) Вывести деньги,
2) Посмотреть баланс,
3) Внести деньги,
4) Выход
"""))
    if action == 1:
        get_balance()
        
    

        

    if action == 4:
        print("До свидания!")
        break
