class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        result = [0]*n

        for i, temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp:
                stackIdx, stackTemp = stack.pop()
                result[stackIdx] = i - stackIdx

            stack.append((i, temp))

        return result