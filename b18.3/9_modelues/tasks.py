# 1. Мини-игра (HARD)
# Битва с компьютером

# У игрока и компьютера:
# 100 HP

# Каждый ход:
# игрок наносит случайный урон (10–30)
# компьютер тоже

# Пока у кого-то HP не станет ≤ 0
# Вывести победителя.


import random

comp_hp = 100
player_hp = 100

while True:
    comp = random.randint(10, 30)
    player = random.randint(10, 30)

    if comp_hp <= 0:
        print("выиграл игрок")
        break
    elif player_hp <= 0:
        print("выиграл компьютер")
        break

    comp_hp -= comp
    print(f"компьютер нанес урон: {comp}    HP игрока = {player_hp}")

    player_hp -= player
    print(f"игрок нанес урон: {player_hp}    HP компьютера = {comp_hp}")
