class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        max_heap = [-num for num in nums]
        heapq.heapify(max_heap)
        while k:
            if k == 1:
                return -max_heap[0]
            k -= 1
            heapq.heappop(max_heap)