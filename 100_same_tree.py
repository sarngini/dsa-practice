# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        """
        draw it out!! what are the conditions that should let this return true versus false?
        """

        if p and q:
            if p.val != q.val:
                return False
            return self.isSameTree(p.right,q.right) and self.isSameTree(p.left,q.left)
        elif not p and not q:
            return True
        else:
            return False
        