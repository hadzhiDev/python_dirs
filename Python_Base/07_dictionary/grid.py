word = input('Enter some words: ')

def encryption(word):
    new_str = ''
    for i in range(0, len(word)):
        if i >= len(word) - 1:
            new_str += word[i]
        else:
            new_str += '#'
    return new_str

print(encryption(word))
