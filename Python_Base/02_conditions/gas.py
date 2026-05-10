gas_marks = ['A80', 'A92', 'A95', 'A98', 'ДТ']

while True :
    type_of_gas = int(input(f"""
Choose the mark of gas: 
1 - {gas_marks[0]}
2 - {gas_marks[1]}
3 - {gas_marks[2]}
4 - {gas_marks[3]}
5 - {gas_marks[4]}
6 - EXIT
"""))
    number_of_liters = int(input('Enter the number of liters: '))

    if type_of_gas == None or number_of_liters == None :
        print('Please, choose the mark of gas or enter the number of liters')
        continue
    
    if type_of_gas == 1 :
        print(number_of_liters * 18.50)
    elif type_of_gas == 2 :
        print(number_of_liters * 21.90)
    elif type_of_gas == 3 :
        print(number_of_liters * 23.20)
    elif type_of_gas == 4 :
        print(number_of_liters * 24.40)
    elif type_of_gas == 5 :
        print(number_of_liters * 15.80)
    elif type_of_gas == 6 :
        break
