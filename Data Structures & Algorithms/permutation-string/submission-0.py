class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False
        n = len(s1)
        have, need = {}, {}

        for c in s1:
            need[c] = need.get(c,0) + 1
        
        for right, c in enumerate(s2):
            have[c] = have.get(c, 0) + 1
            if right >= n :
                old = (s2[right-n])
                have[old] -= 1
                if have[old] == 0:
                    have.pop(old)
            if have == need:
                return True
        
        return False

