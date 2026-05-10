from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):

    def bubble_sort(self, array: list):
        for i in range(len(array)):
            for j in range(len(array)-i-1):
                if array[j] > array[j+1]:
                    array[j], array[j+1] = array[j+1], array[j]
        return array
    

    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(-1)
        current = dummy

        while list1 and list2:
            if list1.val < list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next

        current.next = list1 if list1 else list2

        return print(type(list1))


solution = Solution()
solution.mergeTwoLists([12, 3, 3, 434, 545,], [])

# print(type(res))



# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
    

# # Create nodes with values 1, 2, 3, 4, and 5
# node1 = ListNode(1)
# node2 = ListNode(2)
# node3 = ListNode(3)
# node4 = ListNode(4)
# node5 = ListNode(5)

# # Link the nodes together in ascending order
# node1.next = node2
# node2.next = node3
# node3.next = node4
# node4.next = node5

# # Head of the linked list
# head = node1

# print(type(head), head)