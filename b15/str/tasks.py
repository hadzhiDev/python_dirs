# example = "LXXX"

# roman_numbers = ["I", "V", "X", "L", "C", "D", "M"]
# roman_values = [1, 5, 10, 50, 100, 500, 1000]

# res = 0

# skip_next = False
# success = True

# for i in range(len(example) -1, -1, -1):
#     if skip_next:
#         skip_next = False
#         continue

#     index_of = roman_numbers.index(example[i])
#     prev_index_if = roman_numbers.index(example[i-1])
#     # two_prev = roman_numbers.index(example[i-2])

#     # if example[i] == example[i-2] and example[i] != example[i-1] and i -2 != -1:
#     #     print("Enter a valid Roman number")
#     #     success = False
#     #     break

#     if index_of > prev_index_if and i != 0:
#         res += roman_values[index_of] - roman_values[prev_index_if]
#         skip_next = True
#         continue
#     else:
#         res += roman_values[index_of]

# if success:
#     print(res)


example = "DLXIV"

roman_numbers = ["I", "V", "X", "L", "C", "D", "M"]
roman_values = [1, 5, 10, 50, 100, 500, 1000]

res = 0

i = len(example) - 1

while i > -1:
    index_of = roman_numbers.index(example[i])
    prev_index_if = roman_numbers.index(example[i-1])
    amount_to_plus = 0
    if index_of > prev_index_if and i != 0:
        amount_to_plus = roman_values[index_of] - roman_values[prev_index_if]
        res += amount_to_plus
        i -= 1
    else:
        amount_to_plus = roman_values[index_of]
        res += amount_to_plus
    i -= 1
    
print(res)


# def get_name(text):
#     print(text)

# get_name("Python")
     
