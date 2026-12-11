class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        result = []

        for right, num in enumerate(nums):
            while q and q[0] <= right - k:
                q.popleft()

            while q and nums[q[-1]] <= num:
                q.pop()

            q.append(right)

            if right >= k-1:
                result.append(nums[q[0]])

        return result
            



        