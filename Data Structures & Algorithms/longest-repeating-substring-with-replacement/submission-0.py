class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = best = 0
        seen = {}
        for right, c in enumerate(s):
            seen[c] = seen.get(c, 0) + 1
            size = right-left+1
            while size - max(seen.values()) > k:
                seen[s[left]] -= 1
                left += 1
                size -= 1
            best = max(best, size)
        
        return best