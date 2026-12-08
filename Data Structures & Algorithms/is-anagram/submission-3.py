class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        temp = {}
        for i in range(len(s)):
            temp[s[i]] = temp.get(s[i], 0) + 1
        
        for i in range(len(t)):
            if t[i] in temp:
                temp[t[i]] -= 1
                if temp[t[i]] < 0:
                    return False

        return sum(temp.values()) == 0

