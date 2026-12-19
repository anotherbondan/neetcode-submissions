class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [[p,s] for p,s in zip(position, speed)]

        stack = []

        for p, s in sorted(pair)[::-1]:
            time = (target-p)/s

            top = stack[-1] if stack else 0
            stack.append(time)
            if time <= top:
                stack.pop()
        
        return len(stack)
                
