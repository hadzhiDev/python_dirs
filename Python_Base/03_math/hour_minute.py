num = float(input('Enter the num: '))

minutes = num % 60
hours = num // 60

print(int(hours),':',int(minutes))