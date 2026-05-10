width_of = float(input('enter the width of the cage: '))
width_of_parrot = float(input('enter the width of the parrot: '))

total = 0
i = 0
while width_of >= total :
    total += width_of_parrot
    i += 1
print(i - 1)