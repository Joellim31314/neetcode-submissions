# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def depthDFS(root,depth):    
            if root is None:
                return 0 #maybe return smtg else
            if depth == len(ans):
                ans.append([])
            ans[depth].append(root.val)
            depthDFS(root.left,depth+1)
            depthDFS(root.right,depth+1)  #possibly remove left,right variable
        ans = []
        depthDFS(root,0)
        return ans