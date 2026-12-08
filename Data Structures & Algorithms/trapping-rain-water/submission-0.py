class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left = 0
        right = 0
        prefix = [0]*n
        current = 0
        for i in range(n):
            current = max(current, height[i])
            prefix[i] = current

        current = 0
        suffix = [0]*n
        for i in range(n-1, -1, -1):
            current = max(current, height[i])
            suffix[i] = current

        result = 0
        for i in range(n):
            result += min(prefix[i], suffix[i]) - height[i]


        return result