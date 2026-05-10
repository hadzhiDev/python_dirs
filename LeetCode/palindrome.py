def isPalindrome(x):
    """
    :type x: int
    :rtype: bool
    """
    x = str(x)
    num_l = list(x)
    for i in range(1, len(num_l)):
        if num_l[i-1] != num_l[-i]:
            return False
    return True

print(isPalindrome(123321))

# x = str(123321)
# num_l = list(x)
# for i in range(1, len(num_l)):
#     # if num_list[i] != num_list[-i]:
#     print(num_l[i-1], num_l[-i])
