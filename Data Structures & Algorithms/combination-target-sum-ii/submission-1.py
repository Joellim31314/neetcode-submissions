class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        candidates.sort()
        #its the same dfs 
        #build the same yes and no 
        def dfs(i,path,total):
            if total == target:
                ans.append(path.copy())
                return
            if total>target or i+1>len(candidates):
                return
            path.append(candidates[i])
            dfs(i+1,path,total+candidates[i])
            path.pop()
            while i+1<len(candidates) and candidates[i+1]==candidates[i]:
                i+=1
            dfs(i+1,path,total)
        dfs(0,[],0)
        return ans

