year_of_purchase = int(input('Enter the year of purchase of the Isle Manhattan: '))
cost = float(input('Enter the price of the Isle Manhattan when it was bought: '))
percent = int(input('Enter the bank percent: '))
now = int(input('Enter the current year: '))

between = now - year_of_purchase
total = 0

for i in range(between) :
    cost += (cost * percent / 100) 
    total + cost
print(cost)