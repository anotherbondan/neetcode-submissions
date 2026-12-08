class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = set(nums)
        
        maxLength = 0
        current = 0

        for num in arr:
            if num - 1 in arr:
                continue
            else:
                current = num
                length = 0
                while current in arr:
                    length += 1
                    current += 1
                maxLength = max(length, maxLength)

        return maxLength




