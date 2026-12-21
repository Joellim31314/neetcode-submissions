class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        #same using recursive cfs
        #store things downwards
        #base case to stop is when summ num>=target
        ans = []
        def dfs(i,cur,total):
            if target == total:
                ans.append(cur.copy())
                return
            if len(nums)<i+1 or total>target:
                return
            cur.append(nums[i])
            dfs(i,cur,nums[i]+total)
            cur.pop()
            dfs(i+1,cur,total)
        dfs(0,[],0)
        return ans
        #give it index and work it out within dfs
#either keep going down the same num or move one