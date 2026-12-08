# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertHelper(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
            
        if root.left:
            temp = self.invertHelper(root.left) 
        else:
            temp = None

        if root.right:
            root.left = self.invertHelper(root.right)
        else:
            root.left = None

        root.right = temp

        return root


    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        return self.invertHelper(root)