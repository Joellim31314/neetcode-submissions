class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        bucket = []
#either you take or skip
        def dfs(p):
            if p == len(nums):
                ans.append(bucket.copy())#use copy() because appending bucket is just a reference to bucket and bucket change all the time so your final ans will just be bucket so you should save the instance at that moment by using .copy()
                return
            bucket.append(nums[p])
            dfs(p+1)
            bucket.pop()
            dfs(p+1)
        dfs(0)
        return ans