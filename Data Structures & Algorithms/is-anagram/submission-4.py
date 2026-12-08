class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}
        if len(s) != len(t): return False
        for i in s:
            hashmap[i] = hashmap.get(i, 0)+1
        for j in t:
            if j in hashmap:
                hashmap[j] -= 1
                if hashmap[j] == -1: return False
        
        return sum(hashmap.values()) == 0

