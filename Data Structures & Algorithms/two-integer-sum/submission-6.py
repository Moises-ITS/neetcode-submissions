class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = {}
        for i, num in enumerate(nums):
            total = target - num
            if total in m:
                return [m[total], i]
            m[num] = i