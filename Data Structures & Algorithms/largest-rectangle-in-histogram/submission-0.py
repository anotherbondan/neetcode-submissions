class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        result = 0

        for p, h in enumerate(heights):
            start = p
            while stack and h < stack[-1][1]:
                idx, height = stack.pop()
                result = max(result, height*(p-idx))
                start = idx
            stack.append([start,h])

        n = len(heights)
        for idx, height in stack:
            result = max(result, height*(n-idx))
            

        return result