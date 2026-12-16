# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        #return true and false,at any point its false than its done for
        ans = True
        def nodeValid(root,curLeft,curRight):
            if root is None:
                return
            if curLeft is not None or curRight is not None:
                if curLeft is not None and root.val>= curLeft:
                    nonlocal ans 
                    ans = False
                if curRight is not None and root.val<= curRight:
                    ans = False

            nodeValid(root.left,root.val,curRight)
            nodeValid(root.right,curLeft,root.val)

        nodeValid(root,None,None)
        return ans


