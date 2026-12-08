class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = set(nums)
        n = len(nums)
        if n == 0: 
            return 0
        maxLength = 0
        highest = max(arr)
        for i in range(n):
            if nums[i] - 1 not in arr:
                start = nums[i]
                length = 1
            
                while start+1 in arr:
                    length += 1
                    start += 1
            
                maxLength = max(length, maxLength)

        return maxLength
