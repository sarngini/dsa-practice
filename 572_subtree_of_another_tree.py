# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        """
        use this as a helper method: given two trees, return if theyre the same
        decently self-explanatory otherwise?
        """

        if p and q:
            if p.val != q.val:
                return False
            return self.isSameTree(p.right,q.right) and self.isSameTree(p.left,q.left)
        elif not p and not q:
            return True
        else:
            return False

    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if not subRoot:
            return True
        elif not root:
            return False
        elif self.isSameTree(root,subRoot):
            return True
        else: 
            return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
        