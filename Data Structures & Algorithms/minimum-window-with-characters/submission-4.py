class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""
        if t == s:  return t
        
        need = {}
        for c in t:
            need[c] = need.get(c, 0) + 1
        
        formed = 0
        have = {}
        result = ""
        left = 0
        for right, c in enumerate(s):
            have[c] = have.get(c, 0) + 1
            if c in need and have[c] == need[c]:
                formed += 1
            while formed == len(need):
                if len(result) == 0 or right - left < len(result):
                    result = s[left:right+1]
                have[s[left]] -= 1
                if s[left] in need and have[s[left]] < need[s[left]]:
                    formed -= 1
                left += 1

        return result            