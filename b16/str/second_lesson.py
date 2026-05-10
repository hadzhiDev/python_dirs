s1 = "Hello\nWorld"   # \n — новая строка
# print(s1)


s2 = "Name\tAge"      # \t — таб (отступ)
# print(s2)
# print("Hello\vWorld")
 

s3 = "C:\\new\\test"  # чтобы получить обратный слэш \, нужно экранировать: \\

# print('\\\\')


s4 = "He said 'Hi'"   # можно просто использовать разные кавычки
# print(s4)


s5 = "He said \"Hi\"" # или экранировать кавычки внутри той же строки
# print(s5)


# # Raw-строки: если написать r"...", то \ не интерпретируется:
# # path = r"C:\new\test"


# Основные спецсимволы
# \\ : Обратный слэш
# \' : Одинарная кавычка
# \" : Двойная кавычка
# \n : Перевод строки (новая строка)
# \t : Горизонтальная табуляция




# Срезы (slicing)

text = "Hello, World!"
print(text[:5]) # Hello
print(text[:]) # Hello, World!
print(text[7:]) # World!
print(text[6:7]) # 

# text[start:stop:step]


# start — индекс начала включительно (по умолчанию 0).
# stop — индекс конца исключая (по умолчанию длина строки).
# step — шаг (по умолчанию 1). Может быть отрицательным.


# step не может быть 0 (s[::0] → ValueError: slice step cannot be zero)


# s = 'spameggs'
# print(s[::-1])
# print(s[::2])

# str immutable (неизменный)


strr = "Hello"
# strr[0] = "N"

print("N" + strr[1:]) 
