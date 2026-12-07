# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # we use 2 pointers 
        # one that moves 2 spaces and one that moves only 1
        # if they ever overlap then theres a cycle

        fast = slow = head

        while fast and fast.next and slow:
            fast = fast.next.next 
            slow = slow.next
            if fast == slow:
                return True
        
        return False