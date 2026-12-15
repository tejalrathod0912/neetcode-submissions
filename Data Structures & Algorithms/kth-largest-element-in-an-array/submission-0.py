import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        stack = []

        for num in nums:
            heapq.heappush(stack,num)

            if len(stack )> k:
                heapq.heappop(stack)
        return stack[0]