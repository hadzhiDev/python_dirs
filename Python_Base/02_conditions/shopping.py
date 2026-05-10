cost_of_good = int(input('Enter the price of the good: '))
number_of_goods = int(input('How many products did you get? '))

total_price = cost_of_good * number_of_goods

if total_price >= 5000 and total_price < 10000:
    summ = (total_price * 5) / 100
    print(f"""You have got 5% discount
total sum with a discount price: {total_price - summ}""")
elif total_price >= 10000 :
    summ = (total_price * 10) / 100
    print(f"""You have got 10% discount
total sum with a discount price: {total_price - summ}""")
else :
    print(total_price)