# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        #current biggest node on this path
        #global var to sstore ans
        #at current node check if its good Node
        #good node if current node val>=largest val
        def dfs(root,largest):
            if root is None:
                return 
            if root.val >=largest:
                nonlocal ans
                ans+=1
                largest=root.val
            dfs(root.left,largest)
            dfs(root.right,largest)
        ans = 0
        dfs(root,root.val)
        return ans
