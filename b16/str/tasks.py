# palindrom = "Never odd or even"
# print(palindrom.split(' '))

# print(palindrom.replace(" ", "").lower())
# palindrom2 = palindrom.replace(" ", "").lower()

# print(palindrom)


# for i in range(len(palindrom2)):
#     print(palindrom2[i])


# arr = ["Never", "odd", "or", "even"]

# print(arr)

# arr_to_str = ' '.join(arr)

# print(arr_to_str)


"sport"

# Проверка на палиндром 

# Пользователь вводит строку, нужно проверить, является ли она палиндромом (одинаково читается в обе стороны),
# при этом игнорировать пробелы и регистр.
# Пример: "Never odd or even" → палиндром


old_text = input("Enter text: ")

# print(text.replace(" ", "").lower())

new_text = old_text.replace(" ", "").lower()

# print(old_text)
# print(new_text)

if new_text == new_text[::-1]:
    print("Palindrom")
else:
    print("Ne Palindrom")

# s = "python"

# print(s[:-1:-1])

# stroka[start:stop:shag]
# print(s)
# print(s[::-1])