# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # O(n) time complexity, O(1) space complexity
        # realize that next takes the next value in a linked list, 
        # prev is the NEW created list, curr is a copy of the og
        prev = None
        curr = head


        while curr: ## while curr (the list) is not at the end
            nxt = curr.next ## placeholder var has next value in the list
            curr.next = prev ## the next value in list becomes its reversed counterpart
            prev = curr ## replace the value with what it should be (the reversed one)
            curr = nxt ## replace current value with what was swapped

        return prev