num = str(input('Enter a three-digit number: '))
temp = ''

for i in range(len (num) -1, -1, -1) :
    temp += num[i] 

print(int(temp) - int(num))
