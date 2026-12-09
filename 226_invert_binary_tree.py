# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        """
        how does a binary tree work? essentially a linked list with two sides
        make sure to swap SIMULTANEOUSLY (called tuple unpacking)
        use recursion to go down the tree
        """

        if not root: 
            return None
        else:
            root.right,root.left = root.left,root.right
            if root.left:
                self.invertTree(root.left)
            if root.right:
                self.invertTree(root.right)
            return root