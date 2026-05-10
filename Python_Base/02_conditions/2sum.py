nums = [2,7,11,15]
target = 9

first = 0
second = 0
for i in nums:
    for j in nums:
        if j + i == target:
            first = nums.index(j)
            second = nums.index(i)
            

list[first, second]
print(first, second)