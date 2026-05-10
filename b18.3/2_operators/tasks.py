# money = int(input("vvedite velichinu vklada: "))
# days = int(input("vvedite srok vklada (dney): "))
# percantage = float(input("vvedite procentnuyu stavku vklada: "))


# godovy_doxod = (money * percantage) / 100 # 1140

# term = 365 / days # 4.05

# result = godovy_doxod / term
# money = money + result

# print("summa po okonchaniyu vklada: ", money)


# num = 245

# sotni = num // 100
# desyatki = (num // 10) % 10
# edinitsy = num % 10

# print("sotni: ", sotni) # 2
# print("desyatki: ", desyatki) # 4
# print("edinitsy:", edinitsy) # 5

# print("summa: ", sotni + desyatki + edinitsy) # 11


# num = 23

# num % 2 != 0



age = int(input("vvedite vozrast: "))
experience = int(input("vvedite staj raboty: "))

if age >= 18 and age <= 40 and experience > 5:
    print("prinimaem")
else:
    print("ne prinimaem")

