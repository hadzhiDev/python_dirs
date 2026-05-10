import string

st = 'the sunset sets at twelve oclock'

new_st = ''
for i in range(len(st)):
    if not st[i] == ' ':
        new_st += f'{string.ascii_letters.index(st[i])+1} '

print(new_st)