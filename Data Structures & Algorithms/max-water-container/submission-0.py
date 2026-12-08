class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        n = len(heights)
        left = 0
        right = n-1

        while left < right:
            height = min(heights[left], heights[right])
            width = right - left
            area = width * height
            result = max(result, area)
            if heights[left] <= heights[right]:
                left += 1
            else: right -= 1

        return result



