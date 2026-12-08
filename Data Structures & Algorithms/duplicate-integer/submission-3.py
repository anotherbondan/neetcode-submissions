class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        memo = set()
        for num in nums:
            if num not in memo:
                memo.add(num)
            else:
                return True
        return False