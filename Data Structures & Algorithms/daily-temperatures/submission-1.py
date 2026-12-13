class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0]*len(temperatures)
        n = len(temperatures)

        for day, temp in enumerate(temperatures):
            count = 0
            while stack and temp > stack[-1][1]:
                stackIdx, stackTemp = stack.pop()
                result[stackIdx] = day - stackIdx
            stack.append((day, temp))


        return result



        

