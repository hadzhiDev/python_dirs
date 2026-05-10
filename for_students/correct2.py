str1 = "(()())()"


def check(str):
    count = 0

    for a in str1:
        if a == "(":
            count += 1
        else:
            count -= 1
        if count == -1:
            return False
    if count == 0:
        return True
    else :
        return False
    

print(check(str1))

    