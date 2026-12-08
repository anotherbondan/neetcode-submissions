class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = set(nums)
        n = len(nums)

        maxLength = 0

        for i in range(n):
            length = 1
            if nums[i] - 1 not in arr:
                while nums[i] + 1 in arr:
                    length += 1
                    nums[i] +=1
            
            maxLength = max(length, maxLength)
        
        return maxLength
            
                
