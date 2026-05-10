# word = input('Enter some words: ')
word = 'the-stealth-warrior'
word2 = "The_Stealth_Warrior"

def from_snake_to_camel(word):
    new_str = ''
    for i in range(0, len(word)):
        if not word[i] == '_' and not word[i] == '-':
            if word[i-1] == '_' or word[i-1] == '-':
                new_str += word[i].upper()
            else:
                new_str += word[i]
        # if word[i] == '_' or word[i] == '-':
        #     new_str += word[i+1].upper()
        #     i += 2
        # else:
        #     new_str += word[i]
    return new_str

print(from_snake_to_camel(word))
print(from_snake_to_camel(word2))