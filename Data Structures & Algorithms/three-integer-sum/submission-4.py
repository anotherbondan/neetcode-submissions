class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        result = []
        for i in range(n-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            a = nums[i]
            if a > 0:
                break
            left = i+1
            right = n-1
            while left < right:
                b = nums[left]
                c = nums[right]
                total = a + b + c
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    result.append([a, b, c]) 
                    right -= 1
                    left += 1
                    while left < right and nums[left] == nums[left-1]: left += 1
                    while left < right and nums[right] == nums[right+1]: right -= 1
                
        return result