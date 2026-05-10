# s = "1232314"
# s2 = "bukvy#"
# s3 = "1234bukvy"


# print(s.isdigit()) # True
# print(s.isalpha()) # False

# print(s2.isdigit()) # False
# print(s2.isalpha()) # True

# print(s3.isalnum()) # True
# print(s2.isalnum()) # True


# name = "python"

# print(name.islower()) # True

# name = "PYTHON"

# print(name.isupper()) # True


# symbols = " \n \t \r \v \f "

# print(symbols.isspace()) # 


# text = "hoji"

# new_text = text.upper()

# print(text)



text = "Python is not easy anymore"

# print(text.startswith("P"))
# print(text.startswith("JS"))

# print(text.endswith("anymore"))
# print(text.endswith("Python"))

# print(text.count("o"))

# text = "PYTHON, JS"

# new_text = text.title()

# print(new_text) # 


# string = "ololo is warm"

# # new_str = string.replace("warm", "cold")
# new_str = string.replace("o", "O", 2)

# print(new_str)


text = "python_easy" # pythonEasy
# text = "jsHard"

new_text = ''

for i in range(len(text)):
    if text[i] == "_":
        new_text += ""
        new_text += text[i+1].capitalize()
        i += 1
        continue
    new_text += text[i]

print(new_text)

