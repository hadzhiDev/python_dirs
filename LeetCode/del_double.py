class Solution:
    # def bubble_sort(self, array: list):
    #     for i in range(len(array)):
    #         for j in range(len(array)-i-1):
    #             if array[j] > array[j+1]:
    #                 array[j], array[j+1] = array[j+1], array[j]
    #     return array

    def removeDuplicates(self, nums: list[int]) -> int:
        new_ar = []
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                if nums[i] != nums[j]:
                    new_ar.append(nums[i])
        # return list(range(1, len(res)+1))
        return new_ar
    

solution = Solution()
res = solution.removeDuplicates([1,1,2])
print(res)


# nums = [23, 23, 32]
# new_list = nums
# new_list.remove(23)
# print(nums)
