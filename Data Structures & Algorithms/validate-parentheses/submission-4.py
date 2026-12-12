class Solution:
    def isValid(self, s: str) -> bool:
        storage = {")":"(", "}":"{", "]":"["}
        stack = []

        for c in s:
            if c in storage:
                if stack and stack[-1] == storage[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return len(stack) == 0