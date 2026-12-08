# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        self.res = 0
        self.height(root) #why self
        return self.res
    def height(self,node):#why self?
        if node is None:
            return 0
        left = self.height(node.left)
        right = self.height(node.right)
        self.res = max(self.res,left+right)
        return max(left,right)+1

