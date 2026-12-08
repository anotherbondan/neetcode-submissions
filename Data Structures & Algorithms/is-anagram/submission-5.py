class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        temp = {}
        count = 0

        for i in s:
            temp[i] = temp.get(i, 0) + 1
            count +=1

        for j in t:
            if j in temp:
                temp[j] -= 1
                count -= 1
                if temp[j] == -1: return False
        
        return count == 0