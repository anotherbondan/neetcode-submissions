class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        result = 0
        memo = {}

        for right in range(len(s)):
            char = s[right]

            if char in memo and memo[char] >= left:
                left = memo[char] + 1

            memo[char] = right

            result = max(result, right - left + 1)

        return result