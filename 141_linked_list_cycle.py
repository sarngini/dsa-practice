# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        floyd's tortoise and the hare algorithm:
        if a fast pointer jumps two steps each time and a slow jumps one
        if there is a loop, the slow will catch up to the fast eventually
        if the fast reaches the end, there is no cycle
        works in only O(1) time, therefore good
        """
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        return False