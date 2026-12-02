class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def dfs(visit, subset):
            if len(subset) == len(nums):
                res.append(subset.copy())
                return
            for j in range(len(nums)):
                if not visit[j]:
                    visit[j] = True
                    subset.append(nums[j])
                    dfs(visit, subset)
                    subset.pop()
                    visit[j] = False
        dfs([False] * len(nums), [])
        return res
