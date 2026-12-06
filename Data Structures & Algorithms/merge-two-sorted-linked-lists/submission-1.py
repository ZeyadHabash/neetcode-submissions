# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        head = temphead = ListNode()

        while list1 and list2:
            if list1.val <= list2.val:
                temphead.next = list1
                list1 = list1.next
            else:
                temphead.next = list2
                list2 = list2.next
            temphead = temphead.next

        if list1:
            temphead.next = list1
        if list2:
            temphead.next = list2

        return head.next