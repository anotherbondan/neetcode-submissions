class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        n = len(nums)
        nums = sorted(nums)
        for i in range(n):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            a = nums[i]
            target = -a
            left = i+1
            right = n-1
            while left < right:
                b = nums[left]
                c = nums[right]
                if b + c < target:
                    left += 1
                elif b + c > target:
                    right -= 1
                else:
                    result.append([a, b, c]) 
                    right -= 1
                    left += 1
                    while left < right and nums[left] == nums[left-1]: left += 1
                    while left < right and nums[right] == nums[right+1]: right -= 1
                
        return result