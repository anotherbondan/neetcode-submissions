class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        left = 0
        charFound = {}
        longest = 0
        for right in range(n):
            if s[right] in charFound and charFound[s[right]] >= left:
                left = charFound[s[right]] + 1
            charFound[s[right]] = right
            length = right - left + 1
            longest = max(length, longest)
        
        return longest