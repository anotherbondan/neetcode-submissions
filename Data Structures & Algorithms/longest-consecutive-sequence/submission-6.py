class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = set(nums)
        n = len(nums)

        maxLength = 0

        for num in arr:
            length = 1
            current = num
            if current - 1 not in arr:
                while current + 1 in arr:
                    length += 1
                    current +=1
            
            maxLength = max(length, maxLength)
        
        return maxLength
            
                
