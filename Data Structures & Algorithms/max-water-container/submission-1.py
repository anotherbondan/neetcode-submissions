class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        result = 0

        while left < right:
            h = min(heights[left], heights[right])
            result = max(result, h * (right - left))

            if heights[left] <= heights[right]:
                old_height = heights[left]

                while left < right and heights[left] <= old_height:
                    left += 1
            else:
                old_height = heights[right]

                while left < right and heights[right] <= old_height:
                    right -= 1

        return result