class Solution(object):
    roman = [
        'I', 'V', 'X',
        'L', 'C', 'D', 'M'
    ]
    ints = [
        1, 5, 10,
        50, 100, 500, 1000
    ]

    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        sum = 0
        i = 0
        if len(s) == 1:
            idx = self.roman.index(s[i])
            return print(self.ints[idx])
        else:
            while i < len(s)-1:
                idx = self.roman.index(s[i])
                next_idx = self.roman.index(s[i+1])
                if idx < next_idx:
                    sum += self.ints[next_idx] - self.ints[idx]
                    print(sum, self.ints[idx], i)
                    i += 2
                else :
                    sum += self.ints[idx]
                    print(sum, self.ints[idx], i)
                    i += 1
                
            idx = self.roman.index(s[-2])
            next_idx = self.roman.index(s[-1])
            if not idx < next_idx:
                return print(sum + self.ints[next_idx],)
            else:
                return print(sum)


solution = Solution()
# solution.romanToInt('LVIII')
# solution.romanToInt('MCMXCIV')
solution.romanToInt('MCMXCIV')


# roman = [
#     'I', 'V', 'X',
#     'L', 'C', 'D', 'M'
# ]

# ints = [
#     1, 5, 10,
#     50, 100, 500, 1000
# ]

# s = 'MCMXCIV'

# sum = 0
# i = 0
# while i < len(s)-1:
#     idx = roman.index(s[i])
#     next_idx = roman.index(s[i+1])
#     if idx < next_idx:
#         sum += ints[next_idx] - ints[idx]
#         i += 2
#         print(sum, ints[idx], i)
#     else :
#         sum += ints[idx]
#         print(sum, ints[idx])
#         i += 1
    
# idx = roman.index(s[-2])
# next_idx = roman.index(s[-1])
# if not idx < next_idx:
#     print(sum + ints[idx])
# else:
#     print(sum)