parentheses = '{[]}'

def is_valid(str1):
    count1 = 0
    count2 = 0
    count3 = 0

    for i in range(0, len(str1)-1):
        if str1[i] == '(':
            if str1[i+1] == '}' or str1[i+1] == ']':
                return False
        elif str1[i] == '{':
            if str1[i+1] == ')' or str1[i+1] == ']':
                return False
        elif str1[i] == '[':
            if str1[i+1] == ')' or str1[i+1] == '}':
                return False

    for a in str1:
        if a == "(":
            count1 += 1
        elif a == ")":
            count1 -= 1
        if a == "{":
            count2 += 1
        elif a == "}":
            count2 -= 1
        if a == "[":
            count3 += 1
        elif a == "]":
            count3 -= 1
        if count1 == -1 or count2 == -1 or count3 == -1:
            return False
    if count1 == 0 and count2 == 0 and count3 == 0:
        return True
    else :
        return False

print(is_valid(parentheses))
            