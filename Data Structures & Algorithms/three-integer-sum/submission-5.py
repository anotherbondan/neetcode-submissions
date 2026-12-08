class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        result = []

        for i in range(n - 2):
            a = nums[i]

            # Optimization 1: Early termination
            if a > 0:
                break

            # Optimization 2: Skip duplicate a
            if i > 0 and a == nums[i - 1]:
                continue

            left = i + 1
            right = n - 1

            while left < right:
                total = a + nums[left] + nums[right]

                if total < 0:
                    left += 1

                elif total > 0:
                    right -= 1

                else:
                    result.append([a, nums[left], nums[right]])

                    left += 1
                    right -= 1

                    # Skip duplicate b
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Skip duplicate c
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return result