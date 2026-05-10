import random

res = random.randint(1000, 9999)

def random_num():
    return int(''.join(random.choices('0123456789', k=4)))
# print(res,)

print(random_num())