nums = input('Enter the nums: ')

nums_list = nums.split(' ')

new_list = []
for item in set(nums_list):
    new_list.append(int(item))

print(new_list)