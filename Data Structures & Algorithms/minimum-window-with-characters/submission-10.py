class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""

        need = {}
        for c in t:
            need[c] = need.get(c, 0) + 1
        
        have = {}
        left = 0
        formed = 0
        
        best_start = 0
        best_len = float("inf")

        for right, c in enumerate(s):
            have[c] = have.get(c, 0) + 1

            if c in need and have[c] == need[c]:
                formed += 1

            while formed == len(need):
                win_len = right - left + 1

                if win_len < best_len:
                    best_len = win_len
                    best_start = left
                
                have[s[left]] -= 1
                if s[left] in need and have[s[left]] < need[s[left]]:
                    formed -= 1

                left += 1

        if best_len == float("inf"):
            return ""

        return s[best_start:best_start+best_len]
                


        