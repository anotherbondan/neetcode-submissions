class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l<r:
            mid = (l+r)//2
            if nums[mid] > nums[r]:
                l = mid+1
            else:
                r = mid
        
        n = len(nums)
        minIdx = l

        l = 0
        r = n - 1

        while l<=r:
            mid = ((l+r) // 2)
            actualIdx = (mid + minIdx) % n
            if target < nums[actualIdx]:
                r = mid - 1
            elif target > nums[actualIdx]:
                l = mid + 1
            else:
                return actualIdx

        return -1
