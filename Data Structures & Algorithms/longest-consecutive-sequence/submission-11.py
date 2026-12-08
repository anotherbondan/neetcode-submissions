class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = set(nums)
        maxLength = 0
        for num in arr:
            if num - 1 not in arr:
                current = num
                length = 1
                while current+1 in arr:
                    current += 1
                    length += 1
                maxLength = max(length, maxLength)

        return maxLength




