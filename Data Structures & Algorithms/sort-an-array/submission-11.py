from collections import Counter
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        mini, maxi = min(nums), max(nums)
        count = Counter(nums)
        index = 0
        for num in range(mini, maxi+1):
            while count.get(num, 0) > 0:
                nums[index] = num
                index += 1
                count[num] -= 1
        return nums
