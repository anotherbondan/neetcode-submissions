class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memo = {}
        for idx, c in enumerate(nums):
            need = target - c
            if need in memo:
                return [memo[need], idx]
            else: 
                memo[c] = idx
        return []
            